"""Verifica as três soluções com uma enumeração independente dos subconjuntos."""
from itertools import combinations
from mochila import ITENS, recursao_ingenua, top_down, bottom_up


def testar():
    total = 0
    for W in range(19):
        # Enumera os 128 subconjuntos e seleciona o melhor entre os viáveis.
        esperado = max(
            sum(t[2] for t in grupo)
            for k in range(len(ITENS) + 1)
            for grupo in combinations(ITENS, k)
            if sum(t[1] for t in grupo) <= W
        )
        for algoritmo in (recursao_ingenua, top_down, bottom_up):
            valor, itens, peso = algoritmo(ITENS, W)
            assert valor == esperado == sum(t[2] for t in itens)
            assert peso == sum(t[1] for t in itens) <= W
            assert len(set(itens)) == len(itens)
            assert all(t in ITENS for t in itens)
            total += 1
    print(f'{total} verificações aprovadas.')


if __name__ == '__main__':
    testar()
