# This is a sample Python script.

# Press Mayús+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


import math

def area_circulo(radio):
    return math.pi * radio**2

# Solicitar al usuario el radio
radio = float(input("Ingresa el radio del círculo: "))
area = area_circulo(radio)

print(f"El área del círculo con radio {radio} es: {area:.2f}")


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
