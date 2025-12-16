import math

x1, y1, r1 = map(int, input().split())
x2, y2, r2 = map(int, input().split())

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)  # расстояние между центрами
sum_r = r1 + r2                             # сумма радиусов
raz_r = abs(r1 - r2)                        # разница радиусов

if d > sum_r:
    print('Окружности лежат одна вне другой, не касаясь')
elif d == sum_r:
    print('Окружности имеют внешнее касание')
elif raz_r < d < sum_r:
    print('Окружности пересекаются')
elif d == raz_r:
    print('Окружности имеют внутреннее касание')
else:  # d < raz_r
    print('Одна окружность лежит внутри другой, не касаясь')
