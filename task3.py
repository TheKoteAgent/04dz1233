from datetime import datetime
from enum import Enum
import statistics

class Subject(Enum):
    MATH = "Математика"
    PHYSICS = "Фізика"
    CHEMISTRY = "Хімія"
    BIOLOGY = "Біологія"
    HISTORY = "Історія"

class Grade:
    def __init__(self, subject, value, date=None):
        self.subject = subject
        self.value = value
        self.date = date or datetime.now().strftime("%Y-%m-%d")

    def __str__(self):
        return f"{self.subject.value}: {self.value} ({self.date})"

    def __repr__(self):
        return f"Grade({self.subject.name}, {self.value})"

class Student:
    _student_count = 0

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
        Student._student_count += 1

    @classmethod
    def get_student_count(cls):
        return cls._student_count

    @classmethod
    def from_string(cls, student_string):
        name, s_id = student_string.split(',')
        return cls(name.strip(), s_id.strip())

    @staticmethod
    def validate_grade(grade):
        return 1 <= grade <= 12

    def add_grade(self, subject, value):
        if self.validate_grade(value):
            self.grades.append(Grade(subject, value))
        else:
            print(f"Оцінка {value} невалідна!")

    def get_average(self, subject=None):
        relevant_grades = [g.value for g in self.grades if subject is None or g.subject == subject]
        return round(statistics.mean(relevant_grades), 2) if relevant_grades else 0

    def __str__(self):
        return f"Студент: {self.name} (ID: {self.student_id}), Сер. бал: {self.get_average()}"

    def __len__(self):
        return len(self.grades)

    def __getitem__(self, subject):
        return [g.value for g in self.grades if g.subject == subject]

    def __iter__(self):
        return iter(self.grades)

class StudentRegistry:
    def __init__(self):
        self._students = {}

    def add_student(self, student):
        self._students[student.student_id] = student

    def __len__(self):
        return len(self._students)

    def __contains__(self, student_id):
        return student_id in self._students

    def __getitem__(self, student_id):
        return self._students[student_id]

    def __iter__(self):
        return iter(self._students.values())

    def top_students(self, n=5):
        # Сортуємо за середнім балом і повертаємо як генератор
        sorted_students = sorted(self._students.values(), key=lambda s: s.get_average(), reverse=True)
        for student in sorted_students[:n]:
            yield student

    def students_by_average(self, min_average):
        for student in self._students.values():
            if student.get_average() >= min_average:
                yield student

    def get_statistics(self):
        if not self._students: return {}
        all_averages = [s.get_average() for s in self._students.values()]
        return {
            "total_students": len(self._students),
            "global_average": round(statistics.mean(all_averages), 2),
            "max_average": max(all_averages)
        }

# Тестування
registry = StudentRegistry()
student1 = Student("Іван Петренко", "S001")
student2 = Student.from_string("Марія Коваленко,S002")

student1.add_grade(Subject.MATH, 10)
student1.add_grade(Subject.PHYSICS, 9)
student2.add_grade(Subject.MATH, 12)
student2.add_grade(Subject.CHEMISTRY, 11)

registry.add_student(student1)
registry.add_student(student2)

print(f"Кількість студентів: {len(registry)}")
print(f"Середній бал Івана з математики: {student1.get_average(Subject.MATH)}")

print("\nТоп студенти:")
for student in registry.top_students(2):
    print(f"  {student}")

print(f"\nСтатистика: {registry.get_statistics()}")