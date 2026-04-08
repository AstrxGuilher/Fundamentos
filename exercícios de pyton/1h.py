import math

try:
    R=float(input('Digite o valor do raio da circunferencia: '))
    H=float(input('Digite o valor da altura em metros: '))
except Exception as erro:
    print(f'algo deu errado:{erro}')

try:
    area=2*math.pi*R(R+H)

    litros=area/3
    latas= litros/5
    custo=latas*50
except Exception as erro:
    print(f'algo deu errado:{erro}')