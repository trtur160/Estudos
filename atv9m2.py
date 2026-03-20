n = int(input('digite um número: '))

if n < 2:
    print(f'{n} não é um número primo')
else:
    print(f'{n} é um número primo')
    primo = True
for c in range(2, n):
    if n % c == 0:
        primo = False
        break