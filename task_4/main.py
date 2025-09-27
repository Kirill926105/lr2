import math
x = float(input("x: "))
y = float(input("y: "))
z = float(input("z: "))
h = (x ** (y + 1) + math.exp(y - 1) / (1 + x * math.fabs(y - math.tan(z)))) * (1 + math.fabs(y - x)) + ((math.fabs(y - x) ** 2) / 2) - ((math.fabs(y - x) ** 3) / 2)
print(h)