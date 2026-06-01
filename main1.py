import math

def triangle_area_heron(a, b, c ):
    if a + b <= c or a + c <= b or b + c <= a:
        print("Ошибка: треугольник с такими сторонаи не существует ")
        return None
    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return area
area = triangle_area_heron(3, 4, 5)
print(f"Площадь: {area}")
