# Вариант 5
from tkinter import *
from tkinter.messagebox import *
from math import atan


def window_deleted():
    if askyesno("Выход", "Завершить работу?"):
        root.destroy()


def ArctgSeries():
    Lfun = []
    x = Xmin
    while x <= Xmax:
        if abs(x) <= 1.0:
            an = x
            Sum = an
            n = 0
            while abs(an) >= Eps:
                k = -(x ** 2) * (2 * n + 1) / (2 * n + 3)
                an = an * k
                Sum = Sum + an
                n = n + 1
                if n > 10000:
                    break
            Lfun.append((x, Sum))
        else:
            Lfun.append((x, None))
        x += 1 / Kx
    return Lfun


def ArctgShift():
    Lfun = []
    x = Xmin
    while x <= Xmax:
        fun = atan(x) + dY
        Lfun.append((x, fun))
        x += 1 / Kx
    return Lfun


def GetData():
    global Xmax, Xmin, Ymax, Ymin
    global dX, dY, Eps, Kx, Ky
    try:
        tmpXmin = float(ent2.get())
        tmpXmax = float(ent3.get())
        tmpYmin = float(ent4.get())
        tmpYmax = float(ent5.get())
        tmpdX = float(ent6.get())
        tmpdY = float(ent7.get())
        tmpEps = float(ent8.get())
    except ValueError:
        showwarning(
            title="Ошибка ввода",
            message="Все параметры должны быть числами!"
        )
        return False

    if (tmpXmin >= tmpXmax) or (tmpYmin >= tmpYmax) or (tmpdX <= 0) or (tmpEps <= 0):
        showwarning(
            title="Ошибка задания границ",
            message="Должны выполняться неравенства:\n"
                    "Xmax > Xmin;\n"
                    "Ymax > Ymin;\n"
                    "Шаг меток > 0;\n"
                    "Точность Eps > 0"
        )
        return False

    Xmax = tmpXmax
    Xmin = tmpXmin
    Ymax = tmpYmax
    Ymin = tmpYmin
    dX = tmpdX
    dY = tmpdY
    Eps = tmpEps
    Kx = MaxX / abs(Xmax - Xmin)
    Ky = MaxY / abs(Ymax - Ymin)
    return True


def SetMark(a, b, LrBt=1):
    ax_XY = []
    if LrBt:
        ax_XY.append((a, b))
        ax_XY.append((a + 10, b))
    else:
        ax_XY.append((a, b))
        ax_XY.append((a, b - 10))
    cv.create_line(ax_XY, fill="black", width=2)


def plotXY():
    ax_XY = []
    ax_XY.append((5, 5))
    ax_XY.append((MaxX - 5, MaxY - 5))
    cv.create_rectangle(ax_XY, fill="white", outline="green", width=2)

    if Xmin < 0 < Xmax:
        x0_pix = Kx * (0 - Xmin)
        cv.create_line(x0_pix, 5, x0_pix, MaxY - 5, fill="gray", dash=(4, 4))
    if Ymin < 0 < Ymax:
        y0_pix = MaxY - Ky * (0 - Ymin)
        cv.create_line(5, y0_pix, MaxX - 5, y0_pix, fill="gray", dash=(4, 4))

    y = Ymin
    y_pix = MaxY
    flg = False
    while y < Ymax:
        textY = str(round(y, 2))
        SetMark(0, y_pix, 1)
        if flg:
            cv.create_text(15, y_pix, text=textY, anchor=W)
        SetMark(MaxX - 10, y_pix, 1)
        if flg:
            cv.create_text(MaxX - 15, y_pix, text=textY, anchor=E)
        y += dX
        y_pix -= dX * Ky
        flg = not flg

    x = Xmin
    x_pix = 0
    flg = False
    while x < Xmax:
        textX = str(round(x, 2))
        SetMark(x_pix, 0, 0)
        if flg:
            cv.create_text(x_pix, 15, text=textX, anchor=N)
        SetMark(x_pix, MaxY, 0)
        if flg:
            cv.create_text(x_pix, MaxY - 15, text=textX, anchor=S)
        x += dX
        x_pix += dX * Kx
        flg = not flg

    cv.create_text(MaxX - 30, MaxY - 30, text="Ось X", anchor=E, fill="darkgreen")
    cv.create_text(25, 25, text="Ось Y", anchor=W, fill="darkgreen")
    cv.create_text(
        25, 48,
        text="Синий: ряд Тейлора y(x), |x| <= 1",
        anchor=W, fill="blue"
    )
    cv.create_text(
        25, 68,
        text=f"Красный: z(x) = arctg(x) + b (b = {dY})",
        anchor=W, fill="red"
    )


def Fdraw(func, color):
    Lxy = func()
    Lpix = []
    for xy in Lxy:
        if xy[1] is None:
            if len(Lpix) >= 2:
                cv.create_line(Lpix, fill=color, width=2)
            Lpix = []
        else:
            x = Kx * (xy[0] - Xmin)
            y = MaxY - Ky * (xy[1] - Ymin)
            Lpix.append((x, y))
    if len(Lpix) >= 2:
        cv.create_line(Lpix, fill=color, width=2)


def Draw(event=None):
    if not GetData():
        return
    cv.delete("all")
    plotXY()
    Fdraw(ArctgSeries, "blue")
    Fdraw(ArctgShift, "red")


def Final(event):
    window_deleted()


def showXY(event):
    global ID1, ID2
    x = event.x
    y = event.y
    ent0.delete(0, END)
    ent1.delete(0, END)
    ent0.insert(0, str(round(Xmin + x / Kx, 2)))
    ent1.insert(0, str(round(Ymin + (MaxY - y) / Ky, 2)))
    cv.delete(ID1)
    cv.delete(ID2)
    ID1 = cv.create_line(0, y, MaxX, y, dash=(3, 5))
    ID2 = cv.create_line(x, 0, x, MaxY, dash=(3, 5))


if __name__ == "__main__":
    root = Tk()
    root.title("Лабораторная работа №8 - Вариант 5 (arctg(x) и ряд Тейлора)")

    root.protocol("WM_DELETE_WINDOW", window_deleted)
    root.resizable(False, False)

    Kp = 0.7
    MaxX = int(root.winfo_screenwidth() * Kp)
    MaxY = int(root.winfo_screenheight() * Kp)

    cv = Canvas(root, width=MaxX, height=MaxY, bg="white")
    cv.grid(row=0, columnspan=10)
    cv.bind("<Button-1>", showXY)

    Xmin = -3.0
    Xmax = 3.0
    Ymin = -3.0
    Ymax = 3.0

    dY = 1.0
    dX = 0.5
    Eps = 0.001

    ID1 = 0
    ID2 = 0

    Kx = MaxX / abs(Xmax - Xmin)
    Ky = MaxY / abs(Ymax - Ymin)

    lba0 = Label(root, text="X:", width=10, fg="blue", font="Arial 11")
    lba0.grid(row=1, column=0, sticky="e")
    ent0 = Entry(root, width=6, font="Arial 11")
    ent0.grid(row=1, column=1, sticky="w")
    ent0.insert(0, 0)

    lba1 = Label(root, text="Y:", width=10, fg="blue", font="Arial 11")
    lba1.grid(row=2, column=0, sticky="e")
    ent1 = Entry(root, width=6, font="Arial 11")
    ent1.grid(row=2, column=1, sticky="w")
    ent1.insert(0, 0)

    lba2 = Label(root, text="Xmin:", width=10, fg="blue", font="Arial 11")
    lba2.grid(row=1, column=2, sticky="e")
    ent2 = Entry(root, width=6, font="Arial 11")
    ent2.grid(row=1, column=3)
    ent2.insert(0, Xmin)

    lba3 = Label(root, text="Xmax:", width=10, fg="blue", font="Arial 11")
    lba3.grid(row=1, column=4, sticky="e")
    ent3 = Entry(root, width=6, font="Arial 11")
    ent3.grid(row=1, column=5)
    ent3.insert(0, Xmax)

    lba4 = Label(root, text="Ymin:", width=10, fg="blue", font="Arial 11")
    lba4.grid(row=2, column=2, sticky="e")
    ent4 = Entry(root, width=6, font="Arial 11")
    ent4.grid(row=2, column=3)
    ent4.insert(0, Ymin)

    lba5 = Label(root, text="Ymax:", width=10, fg="blue", font="Arial 11")
    lba5.grid(row=2, column=4, sticky="e")
    ent5 = Entry(root, width=6, font="Arial 11")
    ent5.grid(row=2, column=5)
    ent5.insert(0, Ymax)

    lba6 = Label(root, text="Шаг меток:", width=10, fg="blue", font="Arial 11")
    lba6.grid(row=1, column=6, sticky="e")
    ent6 = Entry(root, width=6, font="Arial 11")
    ent6.grid(row=1, column=7)
    ent6.insert(0, dX)

    lba7 = Label(root, text="Смещение b:", width=11, fg="blue", font="Arial 11")
    lba7.grid(row=2, column=6, sticky="e")
    ent7 = Entry(root, width=6, font="Arial 11")
    ent7.grid(row=2, column=7)
    ent7.insert(0, dY)

    lba8 = Label(root, text="Eps:", width=6, fg="blue", font="Arial 11")
    lba8.grid(row=1, column=8, sticky="e")
    ent8 = Entry(root, width=7, font="Arial 11")
    ent8.grid(row=1, column=9, sticky="w")
    ent8.insert(0, Eps)

    btn1 = Button(root, width=18, bg="#ccc", text="Рисовать")
    btn1.grid(row=2, column=8, padx=4, pady=2)
    btn1.bind("<Button-1>", Draw)

    btn2 = Button(root, width=18, bg="#ccc", text="Выход")
    btn2.grid(row=2, column=9, padx=4, pady=2)
    btn2.bind("<Button-1>", Final)

    Draw()

    root.mainloop()
