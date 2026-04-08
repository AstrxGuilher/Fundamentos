import math

try:
     R= float(input("Insira o raio da esfera em metros: "))
except Exception as erro:
    print(f'Um erro ocorreu! Código de erro: {erro}')

try:
    volume=(4/3)*math.pi*R**3
    volume=volume * 1000
except Exception as erro:
    print(f'Um erro ocorreu! Código de erro: {erro}')