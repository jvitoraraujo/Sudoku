"""
Sudoku com SAT solver
Lógica para Computação - Prof. Alexandre Arruda

A ideia: transformar as regras do sudoku em uma fórmula lógica (CNF)
e deixar o solver descobrir os números.

Para cada célula (linha, coluna) e cada valor de 1 a 9 existe uma
variável booleana:  "a célula (l, c) tem o valor v".
São 9 * 9 * 9 = 729 variáveis.
"""
from itertools import combinations
from pysat.solvers import Glucose3

# 0 significa célula vazia
SUDOKU = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

NUMEROS = range(1, 10)


def variavel(linha, coluna, valor):
    """Número único (1 a 729) da variável 'célula (linha, coluna) = valor'."""
    return 81 * (linha - 1) + 9 * (coluna - 1) + valor


def exatamente_um(grupo):
    """Cláusulas que obrigam exatamente uma variável do grupo a ser verdadeira."""
    clausulas = [list(grupo)]                                  # pelo menos uma
    clausulas += [[-a, -b] for a, b in combinations(grupo, 2)]  # nunca duas juntas
    return clausulas


def montar_regras():
    """Todas as regras do sudoku, em CNF."""
    regras = []

    # cada célula tem exatamente um valor
    for l in NUMEROS:
        for c in NUMEROS:
            regras += exatamente_um([variavel(l, c, v) for v in NUMEROS])

    for v in NUMEROS:
        # cada valor aparece uma vez por linha
        for l in NUMEROS:
            regras += exatamente_um([variavel(l, c, v) for c in NUMEROS])

        # cada valor aparece uma vez por coluna
        for c in NUMEROS:
            regras += exatamente_um([variavel(l, c, v) for l in NUMEROS])

        # cada valor aparece uma vez por bloco 3x3
        for bl in (0, 3, 6):
            for bc in (0, 3, 6):
                bloco = [variavel(bl + i, bc + j, v)
                         for i in (1, 2, 3) for j in (1, 2, 3)]
                regras += exatamente_um(bloco)

    return regras


def montar_pistas(tabuleiro):
    """Cada número já preenchido vira uma cláusula de um único literal."""
    return [[variavel(l + 1, c + 1, n)]
            for l, linha in enumerate(tabuleiro)
            for c, n in enumerate(linha) if n != 0]


def resolver(tabuleiro):
    """Devolve o tabuleiro resolvido, ou None se não houver solução."""
    with Glucose3(bootstrap_with=montar_regras() + montar_pistas(tabuleiro)) as solver:
        if not solver.solve():
            return None
        verdadeiras = set(solver.get_model())

    return [[next(v for v in NUMEROS if variavel(l, c, v) in verdadeiras)
             for c in NUMEROS] for l in NUMEROS]


def mostrar(tabuleiro):
    for i, linha in enumerate(tabuleiro):
        if i in (3, 6):
            print("------+-------+------")
        print(" | ".join(" ".join(str(n or ".") for n in linha[j:j + 3])
                         for j in (0, 3, 6)))


if __name__ == "__main__":
    print("Entrada:")
    mostrar(SUDOKU)

    resposta = resolver(SUDOKU)
    print("\nSolução:")
    if resposta:
        mostrar(resposta)
    else:
        print("Este sudoku não tem solução.")
