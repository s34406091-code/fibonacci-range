start = int(input("Введите начало: "))
end = int(input("Введите конец: "))

if start >= end:
    print("Начало должно быть меньше конца")
else:
    fib1 = 0
    fib2 = 1
    found = False
    
    while fib1 <= end:
        if fib1 >= start:
            print(fib1, end=" ")
            found = True
        fib1, fib2 = fib2, fib1 + fib2
    
    if not found:
        print("В заданном диапазоне нет чисел Фибоначчи")
