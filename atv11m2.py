import random
n1 = int(input('digite um número: '))
nr = random.randint (0,11)
contador = 0 
print(f'número sorteado {nr}')
while n1 != nr:
    print('você errou digite o número novamente')
    n1 = int(input('digite um número: '))
    contador +=1
print('você acertou !!!')
print(f'número de tentativas de erradas {contador}')