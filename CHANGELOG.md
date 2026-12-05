# Inscrições e Registros

Uma entrada por versão, da mais recente para a mais antiga. Commits seguem o Conventional Commits 1.0.0.

## [1.2.0] — 2026-12-05

### Núcleo
- Remoção do diretório `assets/` com a capa e os tokens visuais (`chore`).

### Fluxos
- Nenhum.

### Correções
- Estrutura de diretórios do `README.md` atualizada, sem a referência a `assets/chaos/` (`docs`).

## [1.1.0] — 2026-12-05

### Núcleo
- Validação do tabuleiro de entrada, com `ValueError` para formato inválido (`feat`).
- Regras separadas em funções por tipo: células, linhas, colunas e blocos (`refactor`).
- Formatação do tabuleiro isolada em `formatar_tabuleiro`, usada por `mostrar` (`refactor`).
- Tamanho do tabuleiro e do bloco definidos em constantes (`refactor`).
- Identificação dos autores no cabeçalho de `sudoku.py` (`docs`).

### Fluxos
- Nenhum.

### Correções
- Entrada que não é lista ou tupla passou a gerar `ValueError` em vez de `TypeError` (`fix`).
- Fórmula de `variavel` passou a usar `TAMANHO`, de modo coerente com as demais constantes (`fix`).
- Endereço de clonagem do `README.md` ajustado ao nome do repositório (`docs`).

## [1.0.0] — 2026-12-02

### Núcleo
- Modelagem do sudoku 9x9 em CNF com 729 variáveis (`feat`).
- Resolução com o solver Glucose3 do python-sat (`feat`).
- Leitura do tabuleiro de entrada e impressão da solução no terminal (`feat`).

### Fluxos
- Nenhum.

### Correções
- Nenhuma.
