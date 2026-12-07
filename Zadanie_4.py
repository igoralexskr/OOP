class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Student:

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}
        self.average_grade = 0

    def rate_lecture(self, lecturer, course, grade):
        if 10 >= grade > 0:
            if (isinstance(lecturer, Lecturer)
                    and course in self.courses_in_progress
                    and course in lecturer.courses_attached
            ):
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Оценка должна быть числом от 1 до 10.'

    def __str__(self):
        ocenki = []
        for course, grade in self.grades.items():
            ocenki.append(sum(grade) / len(grade))
        self.average_grade = round(sum(ocenki) / len(ocenki), 1)
        return f'Студент:\n' \
               f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}\n' \
               f'Средняя оценка за домашние задания: {self.average_grade}\n' \
               f'Курсы в процессе изучения: {self.courses_in_progress}\n' \
               f'Завершенные курсы: {self.finished_courses}\n'


class Lecturer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}
        self.average_grade = 0

    def __str__(self):
        ocenki = []
        for course, grade in self.grades.items():
            ocenki.append(sum(grade) / len(grade))
        self.average_grade = round(sum(ocenki) / len(ocenki), 1)
        return f'Лектор:\n' \
               f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}\n' \
               f'Средняя оценка за лекции: {self.average_grade}\n'


class Reviewer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if 10 >= grade > 0:
            if (isinstance(student, Student)
                    and course in self.courses_attached
                    and course in student.courses_in_progress
            ):
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'
        else:
            return 'Оценка должна быть числом от 1 до 10'
    def __str__(self):
        return f'Проверяющий:\n' \
               f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}\n'

lecturer_1= Lecturer('Иван', 'Иванов')
lecturer_2= Lecturer('Василий', 'Васильев')
reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Диана', 'Волкова')
student_2 = Student('Ольга', 'Алёхина', 'Ж')
student_1 = Student('Вадим', 'Вадимов', 'М')

student_2.finished_courses += ['Введение в программирование']
student_2.grades = {'Python': [10, 10, 10, 10, 8, 8], 'Java': [10, 7, 8,]}
student_2.courses_in_progress += ['Python', 'Java']
student_1.finished_courses += ['Введение в программирование']
student_1.grades = {'C++': [10, 10, 9, 10, 8, 8], 'Python': [8, 7, 8,]}
student_1.courses_in_progress += ['C++', 'Python']
lecturer_1.courses_attached += ['Python', 'Java']
lecturer_2.courses_attached += ['C++', 'Python']
lecturer_1.grades = {'Python': [10, 7, 8,], 'Java': [9, 10, 10,]}
lecturer_2.grades = {'C++': [9, 7, 8,], 'Python': [9, 10, 9,]}
reviewer_1.courses_attached += ['Python', 'C++']
reviewer_2.courses_attached += ['Java', 'Python']


# print(student_2.__str__())
# print(student_1.__str__())
# print(lecturer_1.__str__())
# print(lecturer_2.__str__())
# print(reviewer_1.__str__())
# print(reviewer_2.__str__())

students = [student_1, student_2]

def average_grade_all_students(students, course):
    average_grades = []
    for student in students:
        if course in student.grades:
            average_grades.append(sum(student.grades[course]) / len(student.grades[course]))
    return f'Средняя оценка всех студентов по курсу {course}: {round(sum(average_grades) / len(average_grades), 1)}'
print(average_grade_all_students(students, 'Python'))

lecturers = [lecturer_1, lecturer_2]

def average_grade_all_lecturers(lecturers, course):
    average_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            average_grades.append(sum(lecturer.grades[course]) / len(lecturer.grades[course]))
    return f'Средняя оценка всех лекторов по курсу {course}: {round(sum(average_grades) / len(average_grades), 1)}'

print(average_grade_all_lecturers(lecturers, 'Python'))