import math 

try:
    R=float(input('Digite o valor do raio: '))
except Exception as erro:
    print(f'Erro em algo:{erro}')
try:
    area= math.pi*R*R
    comprimento= 2*math.pi*R
except Exception as erro:
    print(f'Erro em algo:{erro}')