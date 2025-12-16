cell = input()

col_letter = cell[0]
row_number = int(cell[1])

col_num = ord(col_letter) - ord('a') + 1

if (col_num + row_number) % 2 == 0:
    print('черный')
else:
    print('белый')
