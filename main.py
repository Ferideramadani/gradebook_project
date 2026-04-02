import argparse
import sys
import logging
import os
from gradebook.storage import load_data, save_data
from gradebook import service

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler(sys.stdout)
    ]
)

def main():
    data = load_data()
    
    parser = argparse.ArgumentParser(description="Sistemi i Menaxhimit të Notave (Gradebook)")
    subparsers = parser.add_subparsers(dest="command", help="Komandat e disponueshme")

    
    p_student = subparsers.add_parser("add-student")
    p_student.add_argument("--name", required=True)

    
    p_course = subparsers.add_parser("add-course")
    p_course.add_argument("--code", required=True)
    p_course.add_argument("--title", required=True)

    
    p_enroll = subparsers.add_parser("enroll")
    p_enroll.add_argument("--student-id", type=int, required=True)
    p_enroll.add_argument("--course", required=True)

    
    p_grade = subparsers.add_parser("add-grade")
    p_grade.add_argument("--student-id", type=int, required=True)
    p_grade.add_argument("--course", required=True)
    p_grade.add_argument("--grade", required=True) # E marrim si string për ta validuar te service

    
    p_list = subparsers.add_parser("list")
    p_list.add_argument("type", choices=["students", "courses", "enrollments"])

    
    p_gpa = subparsers.add_parser("gpa")
    p_gpa.add_argument("--student-id", type=int, required=True)

    args = parser.parse_args()

    try:
        if args.command == "add-student":
            new_id = service.add_student(data, args.name)
            print(f"Studenti u shtua me ID: {new_id}")
            
        elif args.command == "add-course":
            data['courses'].append({"code": args.code, "title": args.title})
            print(f"Kursi {args.code} u shtua.")

        elif args.command == "enroll":
            service.enroll_student(data, args.student_id, args.course)
            print(f"Studenti {args.student_id} u regjistrua në {args.course}.")

        elif args.command == "add-grade":
            
            valid_grade = service.parse_grade(args.grade)
            found = False
            for entry in data['enrollments']:
                if entry['student_id'] == args.student_id and entry['course_code'] == args.course:
                    entry['grades'].append(valid_grade)
                    found = True
                    print(f"Nota {valid_grade} u shtua me sukses.")
            if not found:
                print("Gabim: Studenti nuk është i regjistruar në këtë kurs.")

        elif args.command == "gpa":
            gpa = service.compute_gpa(data, args.student_id)
            print(f"GPA për studentin {args.student_id} është: {gpa:.2f}")

        elif args.command == "list":
            for item in data.get(args.type, []):
                print(item)

        save_data(data)

    except Exception as e:
        logging.error(f"Error: {e}")
        print(f"GABIM: {e}")

if __name__ == "__main__":
    main()