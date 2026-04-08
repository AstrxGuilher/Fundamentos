import math

try:
    B=int(input('Digite o valor de B: '))
    C=int(input('Digite o valor de C: '))

except Exception as erro:
    print(f'Erro em algo :{erro}')

try:
    A= B*B + C*C
    math.sqrt=(A)

except Exception as erro:
    print(f'Erro no sistema:{erro}')