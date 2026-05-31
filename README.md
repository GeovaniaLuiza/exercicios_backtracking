# Lista de Exercícios - Backtracking

**Disciplina:** Algoritmos Avançados  
**Professor:** Diogo Winck

## Integrantes

- Nome do Aluno 1
- Nome do Aluno 2

---

# Descrição

Este projeto implementa quatro problemas clássicos utilizando a técnica de **Backtracking** em Python.

Backtracking é uma estratégia de busca que consiste em:

1. Fazer uma escolha;
2. Explorar recursivamente essa escolha;
3. Verificar se ela leva a uma solução válida;
4. Caso não leve, desfazer a escolha (backtrack) e tentar outra alternativa.

---

# Exercício 1 – Permutações de uma String

## Objetivo

Gerar todas as permutações possíveis de uma string contendo caracteres distintos.

## Estratégia Utilizada

A cada chamada recursiva é escolhido um caractere ainda não utilizado.

Quando todos os caracteres já foram escolhidos, uma permutação completa é adicionada ao resultado.

## Exemplo

**Entrada:**

```text
ABC
```

**Saída:**

```text
ABC
ACB
BAC
BCA
CAB
CBA
```

## Complexidade

- Tempo: O(n!)
- Espaço: O(n)

---

# Exercício 2 – Subconjuntos com Soma Alvo

## Objetivo

Encontrar todos os subconjuntos cuja soma seja exatamente igual ao valor alvo.

## Estratégia Utilizada

O algoritmo constrói subconjuntos progressivamente e mantém a soma parcial.

Quando a soma é igual ao alvo, o subconjunto é armazenado.

### Poda Utilizada

Como todos os números são positivos, quando a soma parcial ultrapassa o alvo não é necessário continuar explorando aquela ramificação.

Exemplo:

```text
Soma atual = 8
Alvo = 5
```

Como `8 > 5`, a busca é interrompida naquele ramo.

## Complexidade

- Pior caso: O(2ⁿ)
- Melhor desempenho devido à poda

---

# Exercício 3 – Problema das N-Rainhas

## Objetivo

Encontrar todas as maneiras de posicionar N rainhas em um tabuleiro N×N sem que elas se ataquem.

## Restrições

Uma rainha não pode compartilhar:

- Linha
- Coluna
- Diagonal principal
- Diagonal secundária

## Estratégia Utilizada

O algoritmo posiciona uma rainha por linha.

São utilizados conjuntos para verificar conflitos em tempo constante:

- `colunas`
- `diag_pos` → diagonal principal (`linha + coluna`)
- `diag_neg` → diagonal secundária (`linha - coluna`)

## Resultado para N = 4

O algoritmo encontra exatamente **2 soluções**, conforme esperado pelo enunciado.

## Complexidade

- Aproximadamente O(N!)

---

# Exercício 4 – Sudoku 4×4

## Objetivo

Resolver um Sudoku 4×4 utilizando Backtracking.

## Regras

Cada:

- Linha deve conter os números de 1 a 4 sem repetição;
- Coluna deve conter os números de 1 a 4 sem repetição;
- Bloco 2×2 deve conter os números de 1 a 4 sem repetição.

## Estratégia Utilizada

O algoritmo:

1. Procura uma célula vazia;
2. Testa os números de 1 a 4;
3. Verifica se o número é válido;
4. Continua recursivamente;
5. Caso ocorra erro, desfaz a escolha (backtrack).

## Funções Implementadas

### `encontrar_vazia(tab)`

Localiza a próxima célula contendo valor `0`.

### `valido(tab, linha, col, num)`

Verifica:

- Linha
- Coluna
- Bloco 2×2

### `resolver_sudoku(tab)`

Resolve o tabuleiro utilizando Backtracking.

## Contagem de Chamadas Recursivas

Foi implementado um contador global para registrar o número total de chamadas recursivas realizadas até a solução do problema.

---

# Como Executar

## Requisitos

- Python 3.10 ou superior

## Execução

```bash
python backtracking.py
```

---

# Estrutura do Projeto

```text
.
├── backtracking.py
└── README.md
```

---

# Conclusão

Os exercícios permitiram aplicar a técnica de Backtracking em diferentes contextos:

- Geração de permutações;
- Busca de subconjuntos;
- Problema das N-Rainhas;
- Resolução de Sudoku.

Além disso, foi possível observar o impacto das podas na redução do espaço de busca e na melhoria da eficiência dos algoritmos.