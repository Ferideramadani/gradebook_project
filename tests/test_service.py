import unittest
from gradebook import service

class TestGradebookService(unittest.TestCase):
    def setUp(self):
        
        self.data = {
            "students": [{"id": 1, "name": "Feride"}],
            "courses": [{"code": "PY101", "title": "Python Basics"}],
            "enrollments": []
        }

    def test_add_student_happy_path(self):
        
        new_id = service.add_student(self.data, "Blerta")
        self.assertEqual(new_id, 2)
        self.assertEqual(len(self.data["students"]), 2)

    def test_add_grade_valid(self):
       
        grade = service.parse_grade("95")
        self.assertEqual(grade, 95)

    def test_parse_grade_invalid_edge_case(self):
        
        with self.assertRaises(ValueError):
            service.parse_grade("105") 

if __name__ == '__main__':
    unittest.main()
