print('\033[32m-'*42)
print('-'*42)
print('Execução e resolução da torre de Hanoi')
print('                4 HASTES              ')
print('-'*42)


def hanoi3(n, origem, destino, auxiliar):

    if n == 0:
        return 0

    movimentos = 0

    movimentos += hanoi3(n-1, origem, auxiliar, destino)

    movimentos += 1
    print(f'Mover o disco {n} da haste {origem} para a haste {destino}')

    movimentos += hanoi3(n-1, auxiliar, destino, origem)

    return movimentos


def hanoi4(n, origem, destino, aux1, aux2):

    if n == 0:
        return 0

    if n == 1:
        print(f'Mover o disco 1 da haste {origem} para a haste {destino}')
        return 1

    k = n // 2

    movimentos = 0

    # passo 1
    movimentos += hanoi4(k, origem, aux1, aux2, destino)

    # passo 2
    movimentos += hanoi3(n-k, origem, destino, aux2)

    # passo 3
    movimentos += hanoi4(k, aux1, destino, origem, aux2)

    return movimentos


# programa principal
num_discos = int(input('Digite o número de discos: '))
print('-'*42)

print('\033[0m\nSequencia de movimentos:\n')

total_movimentos = hanoi4(num_discos, 'A', 'D', 'B', 'C')

print('-' *42)
print(f'O total foi de: \033[31m{total_movimentos} movimentos')