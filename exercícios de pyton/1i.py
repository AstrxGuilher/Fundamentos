import math

try:
    x1=int(input('Digite o valor de X1: '))
    y1=int(input('Digite o valor de y1: '))
    x2=int(input('Digite o valor de x2: '))
    y2=int(input('Digite o valor de y2: '))
except Exception as erro:
    print(f'um erro ocorreu!:{erro}')

try:
    distancia= math.sqrt((x2-x1)**2 + (y2 - y1)**2)
    print(f'A distancia entre o ponto({x1,y1}) e o ponto({x2,y2})é{distancia:.2f} ')
except Exception as erro:
    print(f'algo deu errado:{erro}')