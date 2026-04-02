import os
import sys


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gradebook.storage import save_data

def seed():
    initial_data = {
        "students": [
            {"id": 1, "name": "Feride Ramadani"},
            {"id": 2, "name": "Blerta Berisha"}
        ],
        "courses": [
            {"code": "PY101", "title": "Python Essentials"},
            {"code": "DS201", "title": "Design Patterns"}
        ],
        "enrollments": [
            {"student_id": 1, "course_code": "PY101", "grades": [90, 95, 88]}
        ]
    }
    save_data(initial_data)
    print("Databaza u mbush me të dhëna shembull!")

if __name__ == "__main__":
    seed()
