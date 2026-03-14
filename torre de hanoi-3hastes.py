print('\033[34m-' *42)
print('Execução e resolução da torre de Hanoi')
print('                3 HASTES              ')
print('-' *42)
total_movimentos = 0

movimentos = 0

def torres_hanoi(n ,origem, destino, auxiliar):
    global movimentos

    if n == 1:
        movimentos += 1
        print(f' {movimentos}º Mover o disco 1 da haste {origem} para a haste {destino}')
        return

    torres_hanoi(n - 1, origem, auxiliar, destino)
    movimentos += 1
    print(f' {movimentos}º mover o disco {n} da haste {origem} para a haste {destino}')

    torres_hanoi(n - 1, auxiliar, destino, origem)

'''programa principal'''

num_discos = int(input('Digite o número de discos: '))
print('-'*42)

print('\033[0m\nSequencia de movimentos: \n')

torres_hanoi(num_discos,'A','B','C')

print('-\033[0m' *42)
print(f'O total foi de:  \033[31m{movimentos} movimentos.')