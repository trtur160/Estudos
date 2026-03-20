p = float(input('digite o preço do produto: R$ '))
print('\ndigite a sua forma de pagamento:')
print('\033[1m1 - a vista\033[m (desconto 10%)')
print('\033[1m2 - a vista no cartão\033[m (desconto 5%)')
print('\033[1m3 - em até 2x no cartão\033[m (preço normal)')
print('\033[1m4 - em ate 3x ou mais no cartão\033[m (juros de 20%)')


d = int(input('\ndigite um número de (1-4) para selecionar sua forma de pagamento: '))

if d == 1:
    d1 = p * 0.10
    pd1 = p- d1
    print(f'sua compra teve um \033[1mDESCONTO\033[m de (\033[4m\033[1m10%\033[m\033[m) o \033[1mpreço final\033[m é de R${pd1:.2f}')
elif d == 2:
    d2 = p * 0.5
    pd2 = p - d2
    print(f'sua compra teve um \033[1mDESCONTO\033[m de (\033[4m\033[1m5%\033[m\033[m) o \033[1preço final\033[m é de R${pd2:.2f}')
elif d == 3:
    print(f'sua compra não teve \033[1mDESCONTO\033[m, o preço será \033[1normal\033[m de R${p:.2f}')
elif d == 4:
    d3 = p * 1.20
    print(f'sua compra tera o \033[1mJUROS\033[m de (\033[4m\033[1m20%\033[m\033[m) o \033[1preço final\033[m será de {d3:.2f}')