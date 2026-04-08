import math

try:
    H=float(input('Digite o valor da altura em metros: '))
    M=float(input('Digite o valor da massa em quilogramas: '))
except Exception as erro:
    print(f'algo deu errado:{erro}')
try:
    imc= M /H*H
except Exception as erro:
    print(f'algo deu errado:{erro}')
