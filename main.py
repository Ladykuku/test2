def area_trapezod_input():
    try:
        base1 = float(input("Введите длинну первого основания: "))
        base2 = float(input("Введите длинну второго основания: "))
        base3 = float(input("Введите высоту трапеции: "))
        if base1 <=0 or base2 <=0 or height <= 0:
            print("Ошибка все значения должны быть положительными! ")
            return
        area = (base1 + base2) / 2 * height
        print(f "Площадь тапеции с основаниями {base1} и {base2}, высотой {heigt}: {area}")
    except ValueEror:
        print("Ошибка: Введите корректные числовые значения! ")