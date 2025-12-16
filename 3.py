n, m = map(int, input().split('x'))
k = int(input())

flag = False

if k % m == 0:
    strok = k // m
    if strok > 0 and strok < n:
        flag = True

if k % n == 0:
    stolb = k // n
    if stolb > 0 and stolb < m:
        flag = True

if flag:
    print('успешно')
else:
    print('невозможно')
