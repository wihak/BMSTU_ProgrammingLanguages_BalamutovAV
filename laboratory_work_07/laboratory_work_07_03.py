# Вариант 5
import turtle as tr


def function(x, eps=0.001):
    # ln((1 + x) / (1 - x)) через ряд, |x| < 1
    if abs(x) >= 1:
        return None
    an = 2 * x
    n = 0
    y = an
    while True:
        k = (x ** 2) * (2 * n + 1) / (2 * n + 3)
        an = an * k
        y = y + an
        n = n + 1
        if abs(an) < eps:
            break
    return y


def window_size(aX, aY):
    # Окно занимает до 80% экрана в удобной горизонтальной пропорции
    screen = tr.Screen()
    max_width = screen.cv.winfo_screenwidth() * 0.8
    max_height = screen.cv.winfo_screenheight() * 0.8
    Dx = max_height * 1.35
    Dy = max_height
    if Dx > max_width:
        Dx = max_width
        Dy = Dx / 1.35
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
            point_end = (0.1, t)
            point_text = (-0.3, t)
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
        point_text = (max_value - 0.25, -0.6)
    else:
        tr.tiltangle(90)
        tr.goto(0, max_value)
        point_text = (0.15, max_value - 0.4)
    tr.stamp()
    tr.goto(point_text)
    tr.write(ax, font=("Arial", 14, "bold"))


def plot_function(xb, xe, n_max=1000):
    tr.color("green")
    tr.width(3)
    dx = (xe - xb) / n_max

    x = xb
    y = function(x)
    tr.up()
    tr.goto(x, y)
    tr.down()

    while x <= xe:
        x = x + dx
        y = function(x)
        if y is None:
            tr.up()
        else:
            tr.goto(x, y)
            tr.down()


if __name__ == "__main__":
    print("Ряд для ln((1 + x) / (1 - x)) сходится при |x| < 1")
    xb = float(input("Введите Xbeg: "))
    xe = float(input("Введите Xend: "))

    if abs(xb) >= 1 or abs(xe) >= 1:
        print("Будьте внимательны, |x| < 1")
    elif xe <= xb:
        print("Начальное значение должно быть меньше конечного!")
    else:
        # Находим наименьшее и наибольшее значение функции,
        # чтобы график поместился в окно
        n_max = 1000
        dx = (xe - xb) / n_max
        y_min = function(xb)
        y_max = function(xb)
        x = xb
        while x <= xe:
            y = function(x)
            if y < y_min:
                y_min = y
            if y > y_max:
                y_max = y
            x = x + dx

        aX = (int(xb) - 1, int(xe) + 2)
        aY = (int(y_min) - 1, int(y_max) + 2)

        Dx, Dy = window_size(aX, aY)
        tr.setup(Dx, Dy)
        tr.reset()

        tr.setworldcoordinates(aX[0], aY[0], aX[1], aY[1])

        tr.title("laboratory_work_07_03 (Вариант 5): ln((1 + x) / (1 - x)), eps = 0.001")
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

        plot_function(xb, xe, n_max)

        tr.update()
        tr.mainloop()
