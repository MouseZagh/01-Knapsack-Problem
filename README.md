# A Mochila do Explorador

## Arquivos
- mochila.py: três implementações comentadas (Parte 2), com reconstrução da escolha e testes das capacidades 6, 10 e 15.
- RESULTADOS.txt: saída real da execução.

## Executar
Requer Python 3, sem dependências externas. Abra a pasta no VS Code ou no terminal e execute `python mochila.py` (no Windows, também pode usar `py mochila.py`).

## Como funciona
O estado F(i,c) representa o maior valor com os primeiros i itens e capacidade c. Todas as versões comparam excluir o item i com incluí-lo quando couber. A versão A recalcula estados; B guarda valores em um dicionário; C preenche uma matriz. A função reconstruir percorre os itens de trás para frente: quando F(i,c) > F(i-1,c), inclui o item e desconta seu peso. Em empate, não inclui o item atual. As funções pressupõem pesos inteiros positivos e capacidade inteira não negativa, como no enunciado.

Resultados esperados: W=6, valor 18; W=10, valor 28; W=15, valor 37. As três versões imprimem também os itens e o peso total e verificam os resultados com assert.

Nota sobre o enunciado: na página 1, com apenas cinco itens, o exemplo indica valor 15 como ótimo, mas Lanterna + Barraca têm peso 6 e valor 16. Os testes obrigatórios da página 2 usam sete itens e foram mantidos exatamente como fornecidos.

## Testes adicionais
Execute `python testes.py` para verificar as três versões por enumeração independente dos subconjuntos para capacidades de 0 a 18. São 57 verificações.
