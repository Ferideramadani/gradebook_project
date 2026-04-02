import logging

logger = logging.getLogger(__name__)

def add_student(data, name):
    """Shton një student të ri në listë (Pika 4)."""
    if not name.strip():
        raise ValueError("Emri nuk mund të jetë i zbrazët.")
    new_id = max([s['id'] for s in data['students']], default=0) + 1
    data['students'].append({"id": new_id, "name": name})
    return new_id

def enroll_student(data, student_id, course_code):
    """Regjistron një student në një kurs (Pika 4)."""
    st_exists = any(s['id'] == student_id for s in data['students'])
    cr_exists = any(c['code'] == course_code for c in data['courses'])
    
    if not st_exists or not cr_exists:
        raise ValueError("Studenti ose Kursi nuk u gjet!")
    
    data['enrollments'].append({
        "student_id": student_id, 
        "course_code": course_code, 
        "grades": []
    })

def compute_average(grades):
    """Llogarit mesataren e thjeshtë të listës së notave."""
    if not grades: return 0
    return sum(grades) / len(grades)

def compute_gpa(data, student_id):
    """Llogarit GPA-në e studentit (mesatarja e mesatareve të kurseve)."""
    student_enrollments = [e for e in data['enrollments'] if e['student_id'] == student_id]
    if not student_enrollments: return 0
    
    averages = [compute_average(e['grades']) for e in student_enrollments]
    return sum(averages) / len(averages)

def parse_grade(value):
    """Validon nëse nota është numër mes 0-100 (Pika 6)."""
    try:
        grade = int(value)
        if 0 <= grade <= 100:
            return grade
        raise ValueError
    except (ValueError, TypeError):
        raise ValueError(f"Nota '{value}' nuk është valide. Duhet të jetë numër 0-100.")