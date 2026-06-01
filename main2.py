import math

def circle_area(radius):
    if radius < 0:
        raise ValueEror ("Радиус не может быть отрицательным")
    return math.pi * radius ** 2
print(circle_area(5))