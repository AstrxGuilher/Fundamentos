import math

try:
    R= float(input('Digite o raio do tanque em metros: '))
    H= float(input('Digite a altura do tanque em metros: '))
except Exception as erro:
    print(f'algo deu errado:{erro}')

try:
    V=math.pi * (R**2)*H
    litros = V * 1000
    tempo = litros / 1350
except Exception as erro:
    print(f'algo de errado:{erro}')

