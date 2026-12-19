# Вариант 5
from tkinter import Tk, Label, Entry, Button, W, N, E, S, END
from tkinter import Canvas as TkCanvas
from tkinter.messagebox import askyesno, showwarning
from math import atan


class Function:
    def __init__(self, x_min, x_max, step, color="blue", shift=0.0, eps=0.001):
        self.x_min = x_min
        self.x_max = x_max
        self.step = step
        self.color = color
        self.shift = shift
        self.eps = eps

    def value(self, x):
        return 0.0

    def points(self):
        pts = []
        x = self.x_min
        while x <= self.x_max:
            pts.append((x, self.value(x)))
            x += self.step
        return pts


class ArctgSeries(Function):
    def value(self, x):
        if abs(x) > 1.0:
            return None
        an = x
        total = an
        n = 0
        while abs(an) >= self.eps:
            k = -(x ** 2) * (2 * n + 1) / (2 * n + 3)
            an = an * k
            total += an
            n += 1
            if n > 10000:
                break
        return total


class ArctgShift(Function):
    def value(self, x):
        return atan(x) + self.shift


class PlotCanvas:
    def __init__(self, root, width, height):
        self.width = width
        self.height = height
        self.cv = TkCanvas(root, width=width, height=height, bg="white")
        self.cv.grid(row=0, column=0, columnspan=10)

        self.x_min = -3.0
        self.x_max = 3.0
        self.y_min = -3.0
        self.y_max = 3.0
        self.kx = 1.0
        self.ky = 1.0
        self.update_scale()

    def update_scale(self):
        self.kx = self.width / abs(self.x_max - self.x_min)
        self.ky = self.height / abs(self.y_max - self.y_min)

    def to_pixels(self, x, y):
        px = self.kx * (x - self.x_min)
        py = self.height - self.ky * (y - self.y_min)
        return px, py

    def from_pixels(self, px, py):
        x = self.x_min + px / self.kx
        y = self.y_min + (self.height - py) / self.ky
        return x, y

    def clear(self):
        self.cv.delete("all")

    def draw_mark(self, x, y, horizontal=True):
        if horizontal:
            self.cv.create_line(x, y, x + 10, y, fill="black", width=2)
        else:
            self.cv.create_line(x, y, x, y - 10, fill="black", width=2)

    def draw_axes(self, step, shift_b):
        self.cv.create_rectangle(
            5, 5, self.width - 5, self.height - 5,
            fill="white", outline="green", width=2
        )

        if self.x_min < 0 < self.x_max:
            x0, _ = self.to_pixels(0, 0)
            self.cv.create_line(x0, 5, x0, self.height - 5, fill="gray", dash=(4, 4))
        if self.y_min < 0 < self.y_max:
            _, y0 = self.to_pixels(0, 0)
            self.cv.create_line(5, y0, self.width - 5, y0, fill="gray", dash=(4, 4))

        y = self.y_min
        y_pix = self.height
        flag = False
        while y < self.y_max:
            text_y = str(round(y, 2))
            self.draw_mark(0, y_pix, True)
            self.draw_mark(self.width - 10, y_pix, True)
            if flag:
                self.cv.create_text(15, y_pix, text=text_y, anchor=W)
                self.cv.create_text(self.width - 15, y_pix, text=text_y, anchor=E)
            y += step
            y_pix -= step * self.ky
            flag = not flag

        x = self.x_min
        x_pix = 0
        flag = False
        while x < self.x_max:
            text_x = str(round(x, 2))
            self.draw_mark(x_pix, 0, False)
            self.draw_mark(x_pix, self.height, False)
            if flag:
                self.cv.create_text(x_pix, 15, text=text_x, anchor=N)
                self.cv.create_text(x_pix, self.height - 15, text=text_x, anchor=S)
            x += step
            x_pix += step * self.kx
            flag = not flag

        self.cv.create_text(self.width - 30, self.height - 30, text="Ось X", anchor=E, fill="darkgreen")
        self.cv.create_text(25, 25, text="Ось Y", anchor=W, fill="darkgreen")
        self.cv.create_text(25, 48, text="Синий: ряд Тейлора y(x), |x| <= 1", anchor=W, fill="blue")
        self.cv.create_text(25, 68, text=f"Красный: z(x) = arctg(x) + b (b = {shift_b})", anchor=W, fill="red")

    def plot(self, func_obj):
        segment = []
        for x, y in func_obj.points():
            if y is None:
                if len(segment) >= 2:
                    self.cv.create_line(segment, fill=func_obj.color, width=2)
                segment = []
            else:
                segment.append(self.to_pixels(x, y))
        if len(segment) >= 2:
            self.cv.create_line(segment, fill=func_obj.color, width=2)


class GraphApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("Лабораторная работа №8 (ООП) - Вариант 5")
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.close_window)

        kp = 0.7
        self.max_x = int(self.root.winfo_screenwidth() * kp)
        self.max_y = int(self.root.winfo_screenheight() * kp)

        self.canvas = PlotCanvas(self.root, self.max_x, self.max_y)
        self.canvas.cv.bind("<Button-1>", self.show_xy)

        self.cross_h = 0
        self.cross_v = 0
        self.step = 0.5
        self.shift = 1.0
        self.eps = 0.001

        self.create_widgets()
        self.on_draw()

    def make_label(self, text, row, col, width=10):
        lbl = Label(self.root, text=text, width=width, fg="blue", font="Arial 11")
        lbl.grid(row=row, column=col, sticky="e")
        return lbl

    def make_entry(self, row, col, value, width=6):
        ent = Entry(self.root, width=width, font="Arial 11")
        ent.grid(row=row, column=col)
        ent.insert(0, value)
        return ent

    def create_widgets(self):
        self.make_label("X:", 1, 0)
        self.ent_x = self.make_entry(1, 1, 0)
        self.make_label("Y:", 2, 0)
        self.ent_y = self.make_entry(2, 1, 0)

        self.make_label("Xmin:", 1, 2)
        self.ent_xmin = self.make_entry(1, 3, self.canvas.x_min)
        self.make_label("Xmax:", 1, 4)
        self.ent_xmax = self.make_entry(1, 5, self.canvas.x_max)

        self.make_label("Ymin:", 2, 2)
        self.ent_ymin = self.make_entry(2, 3, self.canvas.y_min)
        self.make_label("Ymax:", 2, 4)
        self.ent_ymax = self.make_entry(2, 5, self.canvas.y_max)

        self.make_label("Шаг меток:", 1, 6)
        self.ent_step = self.make_entry(1, 7, self.step)
        self.make_label("Смещение b:", 2, 6, width=11)
        self.ent_shift = self.make_entry(2, 7, self.shift)

        self.make_label("Eps:", 1, 8, width=6)
        self.ent_eps = self.make_entry(1, 9, self.eps, width=7)

        btn_draw = Button(self.root, width=18, bg="#ccc", text="Рисовать")
        btn_draw.grid(row=2, column=8, padx=4, pady=2)
        btn_draw.bind("<Button-1>", self.on_draw)

        btn_exit = Button(self.root, width=18, bg="#ccc", text="Выход")
        btn_exit.grid(row=2, column=9, padx=4, pady=2)
        btn_exit.bind("<Button-1>", self.on_exit)

    def read_inputs(self):
        try:
            x_min = float(self.ent_xmin.get())
            x_max = float(self.ent_xmax.get())
            y_min = float(self.ent_ymin.get())
            y_max = float(self.ent_ymax.get())
            step = float(self.ent_step.get())
            shift = float(self.ent_shift.get())
            eps = float(self.ent_eps.get())
        except ValueError:
            showwarning("Ошибка ввода", "Все параметры должны быть числами!")
            return False

        if (x_min >= x_max) or (y_min >= y_max) or (step <= 0) or (eps <= 0):
            showwarning(
                "Ошибка задания границ",
                "Должны выполняться неравенства:\n"
                "Xmax > Xmin;\nYmax > Ymin;\nШаг меток > 0;\nEps > 0"
            )
            return False

        self.canvas.x_min = x_min
        self.canvas.x_max = x_max
        self.canvas.y_min = y_min
        self.canvas.y_max = y_max
        self.canvas.update_scale()
        self.step = step
        self.shift = shift
        self.eps = eps
        return True

    def on_draw(self, event=None):
        if not self.read_inputs():
            return
        self.canvas.clear()
        self.canvas.draw_axes(self.step, self.shift)

        h = 1.0 / self.canvas.kx
        f1 = ArctgSeries(self.canvas.x_min, self.canvas.x_max, h, color="blue", eps=self.eps)
        f2 = ArctgShift(self.canvas.x_min, self.canvas.x_max, h, color="red", shift=self.shift)
        self.canvas.plot(f1)
        self.canvas.plot(f2)

    def show_xy(self, event):
        x, y = self.canvas.from_pixels(event.x, event.y)
        self.ent_x.delete(0, END)
        self.ent_x.insert(0, str(round(x, 2)))
        self.ent_y.delete(0, END)
        self.ent_y.insert(0, str(round(y, 2)))

        self.canvas.cv.delete(self.cross_h)
        self.canvas.cv.delete(self.cross_v)
        self.cross_h = self.canvas.cv.create_line(0, event.y, self.max_x, event.y, dash=(3, 5))
        self.cross_v = self.canvas.cv.create_line(event.x, 0, event.x, self.max_y, dash=(3, 5))

    def close_window(self):
        if askyesno("Выход", "Завершить работу?"):
            self.root.destroy()

    def on_exit(self, event):
        self.close_window()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = GraphApp()
    app.run()
