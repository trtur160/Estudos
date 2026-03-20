(print('M - Para masculino'))
(print('F - Para feminino'))
s = (input(print('Digite sua sexualidade: '))).upper()

while s not in['M', 'F']:
  print('Você digitou sua sexualidade errado:')
  s = (input(print('Digite sua sexualidade: '))).upper()

print(f'Sua sexualidade é {s}')