import math

a, b = map(int, input().split('x'))
d = math.sqrt(a**2 + b**2)  # диагональ дорожки
if d <= 13:
    print('да')
else:
    print('нет')
