class Student:
    def __init__(self, student_id, name):
        if not name: raise ValueError("Emri nuk mund të jetë i zbrazët")
        self.id = student_id
        self.name = name

    def __str__(self):
        return f"Student: {self.name} (ID: {self.id})"

class Course:
    def __init__(self, code, title):
        if not code or not title: raise ValueError("Kodi dhe titulli duhen plotësuar")
        self.code = code
        self.title = title

    def __str__(self):
        return f"Kursi: {self.title} [{self.code}]"

class Enrollment:
    def __init__(self, student_id, course_code, grades=None):
        self.student_id = student_id
        self.course_code = course_code
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        if not (0 <= grade <= 100):
            raise ValueError("Nota duhet të jetë mes 0 dhe 100")
        self.grades.append(grade)
