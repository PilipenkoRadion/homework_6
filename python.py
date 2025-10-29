# class School_person():
#     input("Добро пожаловать, введите ваши данные ниже!")
#     information_name = int(input("Введите ваше имя: "))
#     information_age = int(input("Введите ваш возраст: "))
#     information_point = int(input("Хотите ли вы узнать ваш средний балл?"))
#     if information_point == "Да":
#         information_point_v1 = int(input("Введите ваш средний балл: "))
#     elif information_point == "Нет":
#         print(f"Ваши данные будут ниже для вас {information_name}")
#     information_class = int(input("Введите ваш школьный класс: "))
#     information_teacher_class = int(input("Введите вашего классного руководителя: "))
#     def school_peson(self, name, age, point, school_class, class_teacher):
#         self.name = name
#         self.age = age
#         self.point = point
#         self.school_class = school_class
#         self.class_teacher = class_teacher
#     def show_information(self):
#         return f"(Рады тебя видеть {self.name}) Ваш возраст: {self.age}\n Ваш средний балл: {self.point}\n Ваш школьный класс: {self.school_class}\n Ваш классный руководитель: {self.class_teacher}\n"
class School_person:
    def __init__(self):
        input("Добро пожаловать, нажмите Enter чтобы продолжить")
        self.name = input("Введите ваше имя: ")
        self.age = int(input("Введите ваш возраст: "))
        answer = input("Хотите ли вы узнать свой средний балл?").lower()
        if answer == "да":
            self.point = float(input("Введите ваш средний балл?"))
        else:
            self.point = None
            print(f"Ваши данные о вашем среднем балле {self.point} будут сохранены {self.name}")
        self.school = int(input("Введите ваш класс (от 1 до 11, 12): "))
        self.class_teacher = input("Введите вашего классного руководителя: ")

    def show_information(self):
        info = f"Рады тебя видеть {self.name} \nВаши данные о вас \nВаше имя: {self.name} \nВаш возраст: {self.age}"
        if self.point is not None:
            info += f"\nВаш средний балл {self.point}"
        info += f"\nТвой класс {self.school} \nТвой классный руководитель {self.class_teacher}"
        return info
students = []
while True:
        print("Предложение: ")
        print("1. Добавить ученика")
        print("2. Удалить ученика")
        print("3. Изменить имя ученика")
        print("4. Изменить возраст ученика")
        print("5. Изменить балл ученика")
        print("6. Изменить класс ученика")
        print("7. Показать данные ученика")
        print("8. Выйти из программы")
        show_information___ = int(input("Введите действие которое хотите выполнить от 1 до 8: "))
        if show_information___ == 1:
            new_student = School_person()
            students.append(new_student)
            print(f"Ученик {new_student.name} был добавлен!")
        elif show_information___ == 7:
            if not students:
                print("Вы не добавили учеников")
            else:
                for i, student in enumerate(students, start=1):
                    print(f"Ученик {i}")
                    print(student.show_information())
        elif show_information___ == 8:
            input("Нажмите Enter для выхода из программы")
            break
        

















            # person_information_safe = School_person()
    # print(person_information_safe.show_information())
    # show_information__ = input("Хотите ли вы выйти из программы?").lower()
    # if show_information__ == "да":
    #     break
    # else:
    #     print("Введдите данные ниже: ")
    # show_information__ = input("Начать программу?").lower()
    # if show_information__ == "да":