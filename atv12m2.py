n1 = int(input('digite o primeiro valor: '))
n2 = int(input('digite o segundo valor: '))

print('1 - somar')
print('2 - multiplicar')
print('3 - maior')
print('4 - novos números')
print('5 - sair do programa')

m = int(input('digite a operação da sua preferencia: '))

while m == (4):
    n1 = int(input('digite o primeiro valor: '))
    n2 = int(input('digite o segundo valor: '))
    print('1 - somar')
    print('2 - multiplicar')
    print('3 - maior')
    print('4 - novos números')
    print('5 - sair do programa')
    m = int(input('digite a operação da sua preferencia: '))

while m not in [1, 2, 3, 4, 5]:
    print('você selecionou a operação errada!!!')
    print('digite novamente')
    n1 = int(input('digite o primeiro valor: '))
    n2 = int(input('digite o segundo valor: '))
    print('1 - somar')
    print('2 - multiplicar')
    print('3 - maior')
    print('4 - novos números')
    print('5 - sair do programa')
    m = int(input('digite a operação da sua preferencia: '))

if m == (1):
    s = n1 + n2
    print(f'{s} é o resultado da soma entre os dois número {n1} + {n2}')
elif m == (2):
    m = n1 * n2
    print(f'{m} é a multiplicação entre os dois números {n1} x {n2}')
elif m == (3):
    if n1 < n2:
     print(f'{n2} é o maior número')   
    elif  n1 > n2:
     print(f'{n1} é o menor número')
    else:
      print(f'os números {n1} e {n2} são iguais')
elif m == (5):
    print('programa finalizado')