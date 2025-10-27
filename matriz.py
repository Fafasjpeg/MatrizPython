#formador de tabelas em py
tabela = [[0,0,0,0,0], [0,0,0,0,0], [0,0,0,0,0], [0,0,0,0,0], [0,0,0,0,0]]

for l in range(0,5):
    for c in range(0,5):
        tabela[l][c] = input(f'insira um valor para [{l}][{c}]')

print('-'*20)

for l in range(0,5):
    for c in range(0,5):
        print(f'{tabela[l][c]:^10}', end='')

    print()

print('-'*20)
