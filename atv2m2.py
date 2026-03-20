i = int(input('digite sua idade: '))

if i <= 18:
    print('você ainda ira se alistar no Exército Brasileiro')
elif i == 18:
    print('você deve se alistar no Exército Brasileiro')
else:
    atraso = i - 18
    print('você passou do tempo de alistamento do Exército Brasileiro')
    print(f'{atraso} ano(s) é o tempo de alistamento que você passou do prazo')