contador = 0
soma = 0
while True:
    n = int(input('digite um valor: '))
    if  n == 999:
      break
    contador += 1
    soma += n
print(f'a soma dos {contador} valores foi {soma}')