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
        return f'Студент:\n'\
               f'Имя: {self.name}\n'\
               f'Фамилия: {self.surname}\n'\
               f'Средняя оценка за домашние задания: {self.average_grade}\n'\
               f'Курсы в процессе изучения: {self.courses_in_progress}\n'\
               f'Завершенные курсы: {self.finished_courses}'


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
        return f'Лектор:\n'\
               f'Имя: {self.name}\n'\
               f'Фамилия: {self.surname}\n'\
               f'Средняя оценка за лекции: {self.average_grade}'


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
        return f'Проверяющий:\n'\
               f'Имя: {self.name}\n'\
               f'Фамилия: {self.surname}\n'

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')


student.finished_courses += ['Введение в программирование']
student.grades = {'Python': [10, 10, 10, 10, 8, 8], 'Java': [10, 7, 8,]}
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'Java']
reviewer.courses_attached += ['Python', 'C++']

student.rate_lecture(lecturer, 'Python', 7)
student.rate_lecture(lecturer, 'Python', 9)
student.rate_lecture(lecturer, 'Java', 7)
print(lecturer.grades)
print(student.__str__())
print(lecturer.__str__())
print(reviewer.__str__())

if student.average_grade >= lecturer.average_grade:
    print('Студент выше')
else:
    print('Лектор выше')