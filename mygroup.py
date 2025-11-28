groupmates = [
    {
        "name": "Александр",
        "surname": "Александрович", 
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 4, 5]
    },
    {
        "name": "Анна",
        "surname": "Афанасьева",
        "exams": ["История", "АиГ", "КТП"], 
        "marks": [5, 4, 4]
    },
    {
        "name": "Иван", 
        "surname": "Будников",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [4, 5, 5]
    },
    {
        "name": "Савелий",
        "surname": "Булгаров",
        "exams": ["Математика", "Физика", "Программирование"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Георгий",
        "surname": "Данилов", 
        "exams": ["Базы данных", "Сети", "ОС"],
        "marks": [4, 4, 4]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(15), 
          u"Экзамены".ljust(35), u"Оценки".ljust(20))
    print("-" * 85)
    for student in students:
        print(student["name"].ljust(15), 
              student["surname"].ljust(15),
              str(student["exams"]).ljust(35), 
              str(student["marks"]).ljust(20))

def filter_students(students, threshold):
    filtered = []
    for student in students:
        avg_mark = sum(student['marks']) / len(student['marks'])
        if avg_mark >= threshold:
            filtered.append(student)
    return filtered

# Вывод всех студентов
print("Все студенты группы УБСТ2303:")
print_students(groupmates)

# Фильтрация по среднему баллу
threshold = float(input("\nВведите средний балл для фильтрации: "))
filtered = filter_students(groupmates, threshold)

print(f"\nСтуденты со средним баллом выше или равным {threshold}:")
if filtered:
    print_students(filtered)
else:
    print("Студентов с таким средним баллом нет")
