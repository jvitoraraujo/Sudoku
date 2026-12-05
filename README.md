<div align="center">

<h1>SUDOKU SAT</h1>

<sub>LÓGICA PARA COMPUTAÇÃO</sub>

<em>Resolução de sudoku 9x9 por meio de satisfatibilidade booleana (SAT).</em>

</div>

---

## 1. Introdução

Este projeto apresenta uma modelagem do sudoku 9x9 como um problema de satisfatibilidade booleana. As regras do jogo são codificadas em uma fórmula na Forma Normal Conjuntiva (CNF), e um SAT solver determina uma atribuição de valores que a satisfaz. Toda atribuição satisfatória corresponde a uma solução válida do tabuleiro.

O trabalho foi desenvolvido para a disciplina Lógica para Computação (Prof. Alexandre Arruda). O tabuleiro de entrada é o fornecido no enunciado da atividade. Para resolver outro sudoku, basta alterar a matriz `SUDOKU` em `sudoku.py`, representando as células vazias por `0`. O tabuleiro deve ter 9 linhas com 9 valores inteiros de 0 a 9; entradas fora desse formato geram um `ValueError` antes da montagem das cláusulas.

## 2. Modelagem

Define-se a variável proposicional `x(l, c, v)`, verdadeira se, e somente se, a célula da linha `l` e coluna `c` contém o valor `v`, com `l, c, v ∈ {1, ..., 9}`. Resultam 729 variáveis, identificadas pela expressão `81·(l−1) + 9·(c−1) + v`.

As restrições do problema são expressas conforme a tabela a seguir.

| Restrição | Codificação em CNF |
|---|---|
| Cada célula contém exatamente um valor | Uma cláusula com os nove literais da célula (ao menos um) e uma cláusula `(¬a ∨ ¬b)` para cada par de literais (no máximo um) |
| Cada valor ocorre exatamente uma vez em cada linha | Mesma construção, aplicada às nove células da linha |
| Cada valor ocorre exatamente uma vez em cada coluna | Mesma construção, aplicada às nove células da coluna |
| Cada valor ocorre exatamente uma vez em cada bloco 3x3 | Mesma construção, aplicada às nove células do bloco |
| Valores previamente preenchidos | Cláusula unitária `(x(l, c, v))` para cada pista do tabuleiro |

Se a fórmula resultante for satisfatível, o modelo retornado pelo solver é decodificado em uma matriz 9x9. Caso contrário, o tabuleiro de entrada não admite solução.

## 3. Estrutura do Projeto

| Componente | Tecnologia | Finalidade |
|---|---|---|
| `sudoku.py` | Python 3 | Geração da CNF, chamada ao solver e apresentação da solução |
| Glucose3 | python-sat | SAT solver utilizado para decidir a satisfatibilidade da fórmula |
| `requirements.txt` | pip | Declaração das dependências |

A função `formatar_tabuleiro(tabuleiro)` devolve a representação textual do tabuleiro. A função `mostrar(tabuleiro)` imprime essa representação no terminal.

```text
.
├── sudoku.py          # modelagem, solver e saída
├── requirements.txt   # dependências
├── CHANGELOG.md       # registro de alterações
├── LICENSE            # licença MIT
└── assets/chaos/      # capa do repositório
```

## 4. Instalação e Execução

```bash
git clone https://github.com/jvitoraraujo/sudoku-sat.git
cd sudoku-sat
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python sudoku.py
```

Saída esperada para o tabuleiro do enunciado:

```text
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

## 5. Histórico de Alterações

As alterações relevantes estão registradas em [`CHANGELOG.md`](CHANGELOG.md). Os commits seguem o padrão Conventional Commits 1.0.0.

## 6. Licença e Autoria

Distribuído sob a licença MIT.

Autoria: João Vitor de Araújo Rocha e Yara Paula Pereira Mendonca.
