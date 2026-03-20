import random
n1 = int(input('digite um número entre 1 a 20: '))

nr = random.randint(1,20)

print(f'lista embaralhada: \033[1;32m{nr}\033[m')

if n1 == nr:
    print(f'você acertou os número \033[1;32m{n1}\033[m !!!')
else:
    print(f'você errou o número \033[1;31m{n1}\033[m: número sorteado \033[1;32m{nr}\033[m.')