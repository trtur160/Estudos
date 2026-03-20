n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
re = (n1 + n2)/2

if re <= 5:
    print(f'\033[1mREPROVADO\033[m sua média foi {re}')
elif 5.0 <= re <= 6.9:
    print(f'\033[1mRECUPERAÇÃO\033[m sua média foi {re}')
else:
    print(f'\033[1mAPROVADO\033[m sua média foi {re}')