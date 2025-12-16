import math

n, k, m = map(int, input().split())

raz = (math.ceil(n*2 / k))
time = raz * m

print(time)
