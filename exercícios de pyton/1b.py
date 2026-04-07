import math

try:
    lado=int(input('Digite o valor do lado do quadrado: '))
except Exception as erro:
    print(f'algo de erro:{erro}')

try:
    area= lado*lado
except Exception as erro:
    print(f'erro no sistema:{erro}')