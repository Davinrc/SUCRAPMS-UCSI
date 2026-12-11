import json
import os

def read_json(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as f:
        return json.load(f)

def write_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    students = read_json("data/students.json")
    courses = read_json("data/courses.json")
    enrollments = read_json("data/enrollments.json")
    return students, courses, enrollments

def display_menu():
    print("=====Smart University Course Registration and Academic Performance Management System=====")
    print("1. Add Student")
    print("2. Display/Search Students")
    print("3. Add/Update Course")
    print("4. Display/Search Courses")
    print("5. Register Student in Course")
    print("6. Record/Update Course Mark")
    print("7. Display Enrolled Courses")
    print("8. Calculate & Display GPA")
    print("9. Generate Academic Reports")
    print("10. Save Data")
    print("11. Exit")
    print("="*90)
    return input("Enter your choice (1-11):").strip()

def add_student(students):
    student_id = input("Enter student ID: ").strip()
    student_name = input("Enter student name: ").strip()
    program = input("Enter student program: ").strip()
    data = {
        "student_id": student_id,
        "name": student_name,
        "program": program
    }
    students.append(data)
    write_json("students.json", students)
    print(f"Student '{student_name}' ({student_id}) added successfully.\n")

def display_students(students, enrollments):
    for student in students:
        print(f"\nID: {student['student_id']} | Name: {student['name']} | Program: {student['program']}")
        student_enrollments = [
            i for i in enrollments if i["student_id"] == student["student_id"]
        ]
        if not student_enrollments:
            print("Enrolled Courses: Null")
        else:
            print("Enrolled Courses:")
            for i in student_enrollments:
                mark = i["mark"] if i["mark"] is not None else "N/A"
                grade = i["grade"] if i["grade"] is not None else "N/A"
                print(f"   ->")

def main():
    students, courses, enrollments = load_data()
    print(f"System started. Loaded {len(students)} student(s), {len(courses)} course(s), and {len(enrollments)} enrollment(s).")

    while True:
        choice = display_menu()
        if choice == "1":
            add_student(students)
             
        elif choice == "2":
            display_students(students, enrollments)
            
        elif choice == "3":
            manage_courses_menu(courses, enrollments)
            
        elif choice == "4":
            display_courses(courses, enrollments)
            
        elif choice == "5":
            register_course(students, courses, enrollments)
            
        elif choice == "6":
            record_grade(students, courses, enrollments)
            
        elif choice == "7":
            display_enrolled_courses(students, courses, enrollments)
            
        elif choice == "8":
            display_student_gpa(students, courses, enrollments)
            
        elif choice == "9":
            generate_reports(students, courses, enrollments)
            
        elif choice == "10":
            save_data(students, courses, enrollments)
            
        elif choice == "11":
            save_data(students, courses, enrollments)
            print("Bye bye")
            break
        
        else:
            print("Invalid: Please enter a number from 1 to 11.")


if __name__ == "__main__":
    main()