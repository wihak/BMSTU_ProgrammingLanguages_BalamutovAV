# Вариант 5
class Node:
    def __init__(self, kind=None, **attrs):
        if kind is not None:
            self.kind = kind
        else:
            self.kind = self.__class__.__name__
        for k, v in attrs.items():
            setattr(self, k, v)


class Программа(Node):
    pass


class Объявл(Node):
    pass


class Присв(Node):
    pass


class Если(Node):
    pass


class Пока(Node):
    pass


class Печать(Node):
    pass


class Возврат(Node):
    pass


class Блок(Node):
    pass


class БинОп(Node):
    pass


class УнОп(Node):
    pass


class Число(Node):
    pass


class Строка(Node):
    pass


class Имя(Node):
    pass
