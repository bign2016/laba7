class Element():
    def __init__(self, value, priority):
        self.value = value
        self.priority = priority

data = []
while True:
    menu = int(input("Выберите действие:\n1.Добавить элемент в очередь\n2.Посмотреть очередь"))
    if menu == 1:
        value = str(input("Введите фамилию "))
        priority = int(input("Введите приоритет "))
        element = Element(value, priority)
        print(element.value)
        print(element.priority)
        data.append(element)
        for i in data:
            current_element = i
            if len(data) > data.index(i) + 1 and i.priority < data[data.index(i) + 1].priority:
                data[data.index(i)] = data[data.index(i) + 1]
                data[data.index(i) + 1] = current_element
    if menu == 2:
        for i in data:
            print("Фамилия: ", i.value)
            print("Приоритет: ", i.priority)
