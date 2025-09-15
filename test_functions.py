import math
import matplotlib.pyplot as plt


# Функція Растрінга
def rastring_function(x, y):
    z = 20 + (x ** 2 - 10 * math.cos(2 * math.pi * x)) + (y ** 2 - 10 * math.cos(2 * math.pi * y))
    return z


# Функція Леві №13
def levi_13(x, y):
    z = (math.sin(3 * math.pi * x) ** 2) + (((x - 1) ** 2) * (1 + math.sin(3 * math.pi * y) ** 2)) + (
            ((y - 1) ** 2) * (1 + math.sin(3 * math.pi * y) ** 2))
    return z


# Функція Стибільського-Танга
def stebilsky_tango(x, y):
    x_part = (x ** 4) - (16 * (x ** 2)) + (5 * x)
    y_part = (y ** 4) - (16 * (y ** 2)) + (5 * y)
    z = (x_part + y_part) * 0.5
    return z


def get_plot(x, y, text):
    plt.plot(x, y, marker='o', linestyle='-', label='Мінімальне значення')

    plt.xlabel('Епоха')
    plt.ylabel('Мінімальне значення функції')
    plt.title(text)
    plt.legend()
    plt.show()
