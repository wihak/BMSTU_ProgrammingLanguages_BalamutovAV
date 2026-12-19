# Вариант 5
fi = open("lab4_in.txt", "rt", encoding="utf-8")

arr = [float(x) for x in fi.readline().split()]

a = float(fi.readline().strip())
b = float(fi.readline().strip())

fi.close()

max_elem = arr[0]
for i in range(1, len(arr)):
    if arr[i] > max_elem:
        max_elem = arr[i]
last_pos_index = -1
for i in range(len(arr)):
    if arr[i] > 0:
        last_pos_index = i

fo = open("lab4_ou.txt", "wt", encoding="utf-8")

fo.write("Начальное состояние: {0}\n".format(arr))
fo.write("Границы: a = {0}, b = {1}\n\n".format(a, b))

if last_pos_index == -1:
    fo.write("Отсутствует положительное значение в массиве.\n")
elif a > b:
    fo.write("Ошибка: Значение a не должно быть больше b.\n")
else:
    sum_elem = 0.0
    for i in range(last_pos_index):
        sum_elem += arr[i]
    
    result = []
    for elem in arr:
        if not (a <= abs(elem) <= b):
            result.append(elem)
            
    result += [0.0] * (len(arr) - len(result))

    fo.write("1) Максимальный элемент списка: {0}\n".format(max_elem))
    fo.write("2) Сумма элементов до последнего положительного: {0}\n".format(sum_elem))
    fo.write("Конечное состояние списка: {0}\n".format(result))

fo.close()