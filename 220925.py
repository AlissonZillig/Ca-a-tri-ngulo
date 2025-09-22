print('Bem vindo ao caça-triângulo! Neste programa, você irá nos passar 3 medidas, então o programa irá dizer se elas podem formar um triângulo ou não.')
l1 = float(input('digite o primeiro lado: '))
l2 = float(input('digite o segundo lado: '))
l3 = float(input('digite o terceiro lado: '))

maior = max(l1, l2, l3)

if maior <= ((l1 + l2 + l3) - maior):
    if l1 == l2 and l2 == l3:
        print('Triângulo equilátero, todos os lados são iguais!')
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print('Triângulo Isósceles, dois lados são iguais')
    else:
        print('Triângulo escaleno, todos os lados são diferentes')

else:
    print('Os valores digitados não tornam possível a criação de um triângulo, '
          'pois a soma de dois lados menores tem de ser maior do que a do maior lado')


