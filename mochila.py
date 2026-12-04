# Trabalho 3 - Escolha de Estratégia: A Mochila do Explorador
# Cada item é uma tupla: (nome, peso, valor).
ITENS = [
    ('Lanterna', 2, 6),
    ('Barraca', 4, 10),
    ('Faca', 1, 3),
    ('Cobertor', 3, 7),
    ('Cantil', 2, 5),
    ('Mapa', 1, 4),
    ('Corda', 5, 9),
]


def reconstruir(itens, W, consultar):
    """Recupera uma seleção ótima a partir dos valores dos estados."""
    escolhidos = []
    c = W
    # Se retirar o último item diminui o valor ótimo, ele deve ser levado.
    # Em caso de empate, deixamos o item de fora.
    for i in range(len(itens), 0, -1):
        if consultar(i, c) > consultar(i - 1, c):
            item = itens[i - 1]
            escolhidos.append(item)
            c -= item[1]
    escolhidos.reverse()  # Mantém a ordem original da lista.
    peso_total = sum(item[1] for item in escolhidos)
    return consultar(len(itens), W), escolhidos, peso_total


def recursao_ingenua(itens, W):
    """Versão A: resolve os estados sem armazenar resultados."""
    def resolver(i, c):
        # Caso-base: nenhum item disponível ou nenhuma capacidade.
        if i == 0 or c == 0:
            return 0
        _, peso, valor = itens[i - 1]
        # Possibilidade 1: não levar o item atual.
        sem = resolver(i - 1, c)
        # Se não couber, a única alternativa é deixá-lo de fora.
        if peso > c:
            return sem
        # Possibilidade 2: levar o item e reduzir a capacidade.
        com = valor + resolver(i - 1, c - peso)
        return max(sem, com)

    # A reconstrução consulta a própria recursão, sem cache.
    return reconstruir(itens, W, resolver)


def top_down(itens, W):
    """Versão B: recursão com memoização explícita."""
    memo = {}

    def resolver(i, c):
        estado = (i, c)
        # Reutiliza o resultado se o estado já foi calculado.
        if estado in memo:
            return memo[estado]
        if i == 0 or c == 0:
            memo[estado] = 0
        else:
            _, peso, valor = itens[i - 1]
            sem = resolver(i - 1, c)
            # Só consideramos incluir o item se ele couber.
            if peso > c:
                memo[estado] = sem
            else:
                com = valor + resolver(i - 1, c - peso)
                memo[estado] = max(sem, com)
        # Armazena antes de retornar para evitar recalcular.
        return memo[estado]

    resolver(len(itens), W)
    return reconstruir(itens, W, resolver)


def bottom_up(itens, W):
    """Versão C: preenche iterativamente uma tabela de estados."""
    n = len(itens)
    # Linha 0 e coluna 0 representam os casos-base.
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        _, peso, valor = itens[i - 1]
        for c in range(1, W + 1):
            # Começa com a melhor solução que não inclui o item.
            dp[i][c] = dp[i - 1][c]
            if peso <= c:
                # Inclui o item apenas se melhorar o valor ótimo.
                com = valor + dp[i - 1][c - peso]
                dp[i][c] = max(dp[i][c], com)
    # Consulta a tabela pronta, sem recursão.
    return reconstruir(itens, W, lambda i, c: dp[i][c])


def main():
    versoes = [
        ('A - Recursão ingênua', recursao_ingenua),
        ('B - Top-down', top_down),
        ('C - Bottom-up', bottom_up),
    ]
    esperados = {6: 18, 10: 28, 15: 37}
    for W in (6, 10, 15):
        print(f'\n=== Capacidade W = {W} ===')
        valores = []
        for nome, algoritmo in versoes:
            valor, escolhidos, peso = algoritmo(ITENS, W)
            nomes = ', '.join(item[0] for item in escolhidos)
            print(f'{nome}: valor ótimo = {valor}; peso total = {peso}')
            print(f'Itens escolhidos: {nomes}')
            # Confere capacidade, valor dos itens e ausência de repetição.
            assert peso <= W
            assert peso == sum(item[1] for item in escolhidos)
            assert valor == sum(item[2] for item in escolhidos)
            assert len(escolhidos) == len(set(escolhidos))
            valores.append(valor)
        assert all(v == esperados[W] for v in valores)
        print('Validação: as três versões produziram o valor esperado.')


if __name__ == '__main__':
    main()
