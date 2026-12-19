# Вариант 5
from math import pi
from random import uniform
import turtle as tr


def function(x, y, r):
    flag = False
    if (((x >= 0 and y >= 0) or (x <= 0 and y <= 0))
            and (x ** 2 + y ** 2 <= r ** 2)):
        flag = True
    elif x <= 0 and y >= 0 and y <= x + r:
        flag = True
    return flag


def window_size(aX, aY):
    # Окно занимает 80% экрана, пропорции как у графика
    screen = tr.Screen()
    max_width = screen.cv.winfo_screenwidth() * 0.8
    max_height = screen.cv.winfo_screenheight() * 0.8
    k = (aX[1] - aX[0]) / (aY[1] - aY[0])
    Dx = max_width
    Dy = Dx / k
    if Dy > max_height:
        Dy = max_height
        Dx = Dy * k
    return int(Dx), int(Dy)


def plot_axis(min_value, max_value, ax="X"):
    tr.up()
    if ax == "X":
        begin = (min_value, 0)
        end = (max_value, 0)
    else:
        begin = (0, min_value)
        end = (0, max_value)
    tr.goto(begin)
    tr.down()
    tr.goto(end)


def plot_mark(min_value, max_value, ax="X"):
    tr.up()
    for t in range(min_value, max_value):
        if ax == "X":
            point_begin = (t, 0)
            point_end = (t, 0.2)
            point_text = (t, -0.5)
        else:
            point_begin = (0, t)
            point_end = (0.2, t)
            point_text = (-0.5, t)
        tr.goto(point_begin)
        tr.down()
        tr.goto(point_end)
        tr.up()
        tr.goto(point_text)
        tr.write(str(t))


def plot_arrow(max_value, ax="X"):
    tr.up()
    tr.shape("triangle")
    tr.resizemode("user")
    tr.shapesize(0.5, 0.9, 1)
    if ax == "X":
        tr.tiltangle(0)
        tr.goto(max_value, 0)
        point_text = (max_value - 0.6, -0.8)
    else:
        tr.tiltangle(90)
        tr.goto(0, max_value)
        point_text = (0.3, max_value - 0.5)
    tr.stamp()
    tr.goto(point_text)
    tr.write(ax, font=("Arial", 14, "bold"))


if __name__ == "__main__":
    r = float(input("Введите значение R: "))

    if r <= 0:
        print("Радиус должен быть больше 0!")
    else:
        # Границы рисунка зависят от введенного R
        aX = (int(-r) - 2, int(r) + 2)
        aY = (int(-r) - 2, int(r) + 2)

        Dx, Dy = window_size(aX, aY)
        tr.setup(Dx, Dy)
        tr.reset()

        Nmax = 10000
        tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])
        tr.title("laboratory_work_07_02 (Вариант 5)")

        tr.ht()
        tr.tracer(0, 0)

        # Точки генерируем в квадрате [-R, R] x [-R, R]
        tr.up()
        mfun = 0
        for n in range(Nmax):
            x = uniform(-r, r)
            y = uniform(-r, r)
            tr.goto(x, y)
            if function(x, y, r):
                tr.dot(3, "green")
                mfun += 1
            else:
                tr.dot(3, "#ffccff")

        tr.width(2)
        tr.color("blue", "blue")

        plot_axis(aX[0], aX[1], "X")
        plot_mark(aX[0], aX[1], "X")
        plot_arrow(aX[1], "X")

        plot_axis(aY[0], aY[1], "Y")
        plot_mark(aY[0], aY[1], "Y")
        plot_arrow(aY[1], "Y")

        # Площадь методом Монте-Карло
        S = (2 * r) * (2 * r)
        Sf = S * mfun / Nmax

        # Реальная площадь: две четверти круга и треугольник
        Sreal = pi * r ** 2 / 2 + r ** 2 / 2
        Er = Sf / Sreal * 100

        fstr = "N = {0:8d}\nNf = {1:8d}\nSf = {2:8.2f}\nS = {3:8.2f}\nEr = {4:8.2f}%"
        meseg = fstr.format(Nmax, mfun, Sf, Sreal, Er)

        tr.up()
        tr.goto(r / 2, r + 0.5)
        tr.write(meseg, font=("Arial", 12, "bold"))
        print(meseg)

        tr.update()
        tr.mainloop()
