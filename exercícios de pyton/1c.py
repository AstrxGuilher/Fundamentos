import math

try:
    L=int(input('Digite o valor do Lado: '))
    H=int(input('Digite o valor da altura: '))
except Exception as erro:
    print(f'algo deu errado:{erro}')

try:
    area=L*H
except Exception as erro:
    print(f'algo deu errado:{erro}')