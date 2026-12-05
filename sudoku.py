"""
Sudoku com SAT solver
Lógica para Computação - Prof. Alexandre Arruda
Alunos: João Vitor de Araújo Rocha e Yara Paula Pereira Mendonca
"""
from itertools import combinations
from pysat.solvers import Glucose3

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

TAMANHO = 9
TAMANHO_BLOCO = 3
NUMEROS = range(1, TAMANHO + 1)


def variavel(linha, coluna, valor):
    return TAMANHO**2 * (linha - 1) + TAMANHO * (coluna - 1) + valor


def exatamente_um(grupo):
    clausula_ao_menos_uma = [list(grupo)]
    clausulas_no_maximo_uma = [
        [-a, -b] for a, b in combinations(grupo, 2)
    ]
    return clausula_ao_menos_uma + clausulas_no_maximo_uma


def regras_das_celulas():
    return [
        clausula
        for linha in NUMEROS
        for coluna in NUMEROS
        for clausula in exatamente_um(
            [variavel(linha, coluna, valor) for valor in NUMEROS]
        )
    ]


def regras_das_linhas():
    return [
        clausula
        for valor in NUMEROS
        for linha in NUMEROS
        for clausula in exatamente_um(
            [variavel(linha, coluna, valor) for coluna in NUMEROS]
        )
    ]


def regras_das_colunas():
    return [
        clausula
        for valor in NUMEROS
        for coluna in NUMEROS
        for clausula in exatamente_um(
            [variavel(linha, coluna, valor) for linha in NUMEROS]
        )
    ]


def regras_dos_blocos():
    regras = []
    inicios = range(0, TAMANHO, TAMANHO_BLOCO)

    for valor in NUMEROS:
        for inicio_linha in inicios:
            for inicio_coluna in inicios:
                bloco = [
                    variavel(linha + 1, coluna + 1, valor)
                    for linha in range(inicio_linha, inicio_linha + TAMANHO_BLOCO)
                    for coluna in range(inicio_coluna, inicio_coluna + TAMANHO_BLOCO)
                ]
                regras.extend(exatamente_um(bloco))

    return regras


def montar_regras():
    return (
        regras_das_celulas()
        + regras_das_linhas()
        + regras_das_colunas()
        + regras_dos_blocos()
    )


def montar_pistas(tabuleiro):
    return [[variavel(l + 1, c + 1, n)]
            for l, linha in enumerate(tabuleiro)
            for c, n in enumerate(linha) if n != 0]


def resolver(tabuleiro):
    validar_tabuleiro(tabuleiro)

    with Glucose3(bootstrap_with=montar_regras() + montar_pistas(tabuleiro)) as solver:
        if not solver.solve():
            return None
        verdadeiras = set(solver.get_model())

    return [[next(v for v in NUMEROS if variavel(l, c, v) in verdadeiras)
             for c in NUMEROS] for l in NUMEROS]


def validar_tabuleiro(tabuleiro):
    if not isinstance(tabuleiro, (list, tuple)) or len(tabuleiro) != TAMANHO:
        raise ValueError("O tabuleiro deve ter 9 linhas.")

    for indice_linha, linha in enumerate(tabuleiro, start=1):
        if not isinstance(linha, (list, tuple)) or len(linha) != TAMANHO:
            raise ValueError(f"A linha {indice_linha} deve ter 9 valores.")
        if any(
            not isinstance(valor, int)
            or isinstance(valor, bool)
            or valor not in range(TAMANHO + 1)
            for valor in linha
        ):
            raise ValueError(
                f"A linha {indice_linha} só pode conter números inteiros de 0 a 9."
            )


def formatar_tabuleiro(tabuleiro):
    linhas_formatadas = []
    largura_bloco = TAMANHO_BLOCO * 2 - 1
    larguras_separador = [largura_bloco + 1] + [
        largura_bloco + 2
    ] * (TAMANHO_BLOCO - 2) + [largura_bloco + 1]
    separador = "+".join("-" * largura for largura in larguras_separador)

    for indice_linha, linha in enumerate(tabuleiro):
        if indice_linha and indice_linha % TAMANHO_BLOCO == 0:
            linhas_formatadas.append(separador)

        blocos = [
            " ".join(
                str(valor or ".")
                for valor in linha[inicio:inicio + TAMANHO_BLOCO]
            )
            for inicio in range(0, TAMANHO, TAMANHO_BLOCO)
        ]
        linhas_formatadas.append(" | ".join(blocos))

    return "\n".join(linhas_formatadas)


def mostrar(tabuleiro):
    print(formatar_tabuleiro(tabuleiro))


if __name__ == "__main__":
    print("Entrada:")
    mostrar(SUDOKU)

    resposta = resolver(SUDOKU)
    print("\nSolução:")
    if resposta:
        mostrar(resposta)
    else:
        print("Este sudoku não tem solução.")
