# ==========================================
# EXERCÍCIO 1 - Permutações de uma String
# ==========================================

def permutacoes(s: str) -> list[str]:
    resultado = []

    # Guarda os caracteres que já foram utilizados
    # na construção da permutação atual.
    usados = set()

    def backtrack(atual):

        # CASO BASE:
        # Quando a quantidade de caracteres escolhidos
        # for igual ao tamanho da string, encontramos
        # uma permutação completa.
        if len(atual) == len(s):
            resultado.append("".join(atual))
            return

        # Tenta usar cada caractere da string.
        for c in s:

            # Só podemos escolher caracteres
            # que ainda não foram utilizados.
            if c not in usados:

                # ESCOLHA
                usados.add(c)
                atual.append(c)

                # EXPLORAÇÃO RECURSIVA
                backtrack(atual)

                # BACKTRACK:
                # desfaz a escolha para tentar
                # outras possibilidades.
                atual.pop()
                usados.remove(c)

    backtrack([])
    return resultado


# ==========================================
# EXERCÍCIO 2 - Subconjuntos com Soma Alvo
# ==========================================

def subconjuntos_soma(nums: list[int], alvo: int):
    resultado = []

    estados_com_poda = 0
    estados_sem_poda = 0

    # Versão com poda
    def backtrack(inicio, soma_atual, conjunto):
        nonlocal estados_com_poda
        estados_com_poda += 1

        # CASO BASE:
        # Encontramos um subconjunto cuja soma
        # é exatamente igual ao alvo.
        if soma_atual == alvo:
            resultado.append(conjunto[:])
            return

        # PODA:
        # Como todos os números são positivos,
        # se a soma parcial ultrapassar o alvo,
        # não faz sentido continuar explorando.
        if soma_atual > alvo:
            return

        for i in range(inicio, len(nums)):

            # ESCOLHA
            conjunto.append(nums[i])

            # EXPLORAÇÃO RECURSIVA
            backtrack(
                i + 1,
                soma_atual + nums[i],
                conjunto
            )

            # BACKTRACK:
            # remove o último elemento escolhido
            # para tentar outras combinações.
            conjunto.pop()

    # Função usada apenas para comparação,
    # contando quantos estados seriam visitados
    # sem utilizar poda.
    def contar_sem_poda(inicio, soma_atual):
        nonlocal estados_sem_poda
        estados_sem_poda += 1

        if inicio == len(nums):
            return

        for i in range(inicio, len(nums)):
            contar_sem_poda(i + 1, soma_atual + nums[i])

    backtrack(0, 0, [])
    contar_sem_poda(0, 0)

    print("Estados visitados COM poda:", estados_com_poda)
    print("Estados visitados SEM poda:", estados_sem_poda)

    return resultado


# ==========================================
# EXERCÍCIO 3 - N-Rainhas
# ==========================================

def n_rainhas(n: int) -> list[list[int]]:
    solucoes = []

    # Conjuntos usados para verificar conflitos em O(1).
    colunas = set()      # Colunas ocupadas
    diag_pos = set()     # Diagonal principal (linha + coluna)
    diag_neg = set()     # Diagonal secundária (linha - coluna)

    def backtrack(linha, posicoes):

        # CASO BASE:
        # Todas as linhas receberam uma rainha.
        if linha == n:
            solucoes.append(posicoes[:])
            return

        # Tenta posicionar uma rainha
        # em cada coluna da linha atual.
        for coluna in range(n):

            # Verifica conflito de coluna.
            if coluna in colunas:
                continue

            # Verifica conflito na diagonal principal.
            if (linha + coluna) in diag_pos:
                continue

            # Verifica conflito na diagonal secundária.
            if (linha - coluna) in diag_neg:
                continue

            # ESCOLHA:
            # Posiciona uma rainha.
            colunas.add(coluna)
            diag_pos.add(linha + coluna)
            diag_neg.add(linha - coluna)
            posicoes.append(coluna)

            # EXPLORAÇÃO RECURSIVA
            backtrack(linha + 1, posicoes)

            # BACKTRACK:
            # Remove a rainha para tentar
            # outra posição possível.
            posicoes.pop()
            colunas.remove(coluna)
            diag_pos.remove(linha + coluna)
            diag_neg.remove(linha - coluna)

    backtrack(0, [])
    return solucoes


def imprimir_solucao(solucao):
    n = len(solucao)

    # Imprime a solução em formato de tabuleiro.
    for linha in range(n):
        for coluna in range(n):
            if solucao[linha] == coluna:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
    print()


# ==========================================
# EXERCÍCIO 4 - Sudoku 4x4
# ==========================================

# Contador global de chamadas recursivas.
chamadas_recursivas = 0


def encontrar_vazia(tab):
    """
    Procura a próxima célula vazia (valor 0).
    Retorna (linha, coluna) ou None se
    o tabuleiro estiver completo.
    """
    for i in range(4):
        for j in range(4):
            if tab[i][j] == 0:
                return (i, j)
    return None


def valido(tab, linha, col, num):
    """
    Verifica se o número pode ser colocado
    na posição (linha, col) respeitando:
    - linha
    - coluna
    - bloco 2x2
    """

    # Verifica a linha.
    for j in range(4):
        if tab[linha][j] == num:
            return False

    # Verifica a coluna.
    for i in range(4):
        if tab[i][col] == num:
            return False

    # Determina o bloco 2x2 correspondente.
    bloco_linha = (linha // 2) * 2
    bloco_col = (col // 2) * 2

    # Verifica o bloco.
    for i in range(bloco_linha, bloco_linha + 2):
        for j in range(bloco_col, bloco_col + 2):
            if tab[i][j] == num:
                return False

    return True


def resolver_sudoku(tabuleiro):
    global chamadas_recursivas

    # Conta quantas chamadas recursivas
    # foram necessárias até resolver.
    chamadas_recursivas += 1

    # Procura uma célula vazia.
    pos = encontrar_vazia(tabuleiro)

    # CASO BASE:
    # Não existem mais células vazias,
    # então o Sudoku está resolvido.
    if pos is None:
        return True

    linha, col = pos

    # Tenta inserir números de 1 a 4.
    for num in range(1, 5):

        if valido(tabuleiro, linha, col, num):

            # ESCOLHA:
            # Coloca o número na célula.
            tabuleiro[linha][col] = num

            # EXPLORAÇÃO RECURSIVA
            if resolver_sudoku(tabuleiro):
                return True

            # BACKTRACK:
            # Remove o número caso ele não
            # leve a uma solução válida.
            tabuleiro[linha][col] = 0

    return False


# ==========================================
# TESTES
# ==========================================

if __name__ == "__main__":

    print("===== EXERCÍCIO 1 =====")
    print(permutacoes("ABC"))

    print("\n===== EXERCÍCIO 2 =====")
    nums = [1, 2, 3, 4, 5]
    alvo = 5
    print(subconjuntos_soma(nums, alvo))

    print("\n===== EXERCÍCIO 3 =====")
    solucoes = n_rainhas(4)

    print("Quantidade:", len(solucoes))

    for i, s in enumerate(solucoes, start=1):
        print(f"Solução {i}: {s}")
        imprimir_solucao(s)

    print("\n===== EXERCÍCIO 4 =====")

    tabuleiro = [
        [1, 0, 0, 4],
        [0, 4, 1, 0],
        [2, 0, 0, 3],
        [4, 0, 0, 1],
    ]

    chamadas_recursivas = 0

    if resolver_sudoku(tabuleiro):
        for linha in tabuleiro:
            print(linha)

        print("Chamadas recursivas:", chamadas_recursivas)
    else:
        print("Sem solução")