def user_rectangle_area():
    try:
        width = float(input("Введите ширину прямоугольника: "))
        heigth = float(input("Введите высоту прямоугольника: "))
        area = width * heigth
        print(f"Площадь прямоугольника: {area}")
    except ValueEror:
        print("Введите числовое значение!")
