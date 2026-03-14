print('Введите начало и конец диапазона через пробел')
a1, a2 = map(int, input().split())

if a1 > a2:
    print('Начало должно быть меньше конца!')

else:
    fb = 0
    fbb = 1
    flag = False
    
    while fb <= a2:
        if fb >= a1:
            print(fb, end=' ')
            flag = True
        fb, fbb = fbb, fbb + fb    
            
            
    if flag == False:
        print('В заданном диапазоне нет чисел Фибоначчи')
