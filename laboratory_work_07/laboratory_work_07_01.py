# Вариант 5
from math import sqrt
import turtle as tr


def function(x):
    if -4 <= x <= -2:
        y = x + 3
    elif -2 < x <= 4:
        y = -x / 2
    elif 4 < x <= 6:
        y = -2
    elif 6 < x <= 10:
        y = sqrt(4 - (x - 8) ** 2) - 2
    else:
        y = None
    return y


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


def plot_function(min_value, max_value, n_max=1000):
    tr.color("green")
    tr.width(3)
    dx = (max_value - min_value) / n_max

    x = min_value
    y = function(x)
    tr.up()
    if y is not None:
        tr.goto(x, y)
        tr.down()

    while x <= max_value:
        x = x + dx
        y = function(x)
        if y is None:
            tr.up()
        else:
            tr.goto(x, y)
            tr.down()


if __name__ == "__main__":
    # Функция определена при -4 <= x <= 10, берем границы с запасом
    aX = (-6, 12)
    aY = (-4, 4)

    Dx, Dy = window_size(aX, aY)
    tr.setup(Dx, Dy)
    tr.reset()

    tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])

    tr.title("laboratory_work_07_01 (Вариант 5)")
    tr.width(2)
    tr.color("blue", "blue")

    tr.ht()
    tr.tracer(0, 0)

    plot_axis(aX[0], aX[1], "X")
    plot_mark(aX[0], aX[1], "X")
    plot_arrow(aX[1], "X")

    plot_axis(aY[0], aY[1], "Y")
    plot_mark(aY[0], aY[1], "Y")
    plot_arrow(aY[1], "Y")

    plot_function(aX[0], aX[1], 1000)

    tr.update()
    tr.mainloop()
