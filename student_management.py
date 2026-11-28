import json
import csv
import os

DATA_FILE = "student_results.json"
CSV_FILE = "student_results.csv"


def calculate_percentage(marks):
    return round(sum(marks) / len(marks), 2)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "Fail"


def calculate_status(percentage):
    return "Pass" if percentage >= 50 else "Fail"


def normalize_student(student):
    """Make older practice records compatible with the current app."""
    marks = [
        float(student.get("english", 0)),
        float(student.get("maths", 0)),
        float(student.get("science", 0)),
    ]
    total = round(sum(marks), 2)
    percentage = calculate_percentage(marks)
    return {
        "name": str(student.get("name", "Unknown")),
        "english": marks[0],
        "maths": marks[1],
        "science": marks[2],
        "total": total,
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "status": calculate_status(percentage),
    }


def load_students():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("Warning: data file format is not a student list. Starting empty.")
            return []
        return [normalize_student(item) for item in data if isinstance(item, dict)]
    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        print(f"Could not read student data: {error}")
        return []


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"{subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def find_student(students, name):
    name = name.strip().casefold()
    for student in students:
        if student["name"].casefold() == name:
            return student
    return None


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name is required.")
        return
    if find_student(students, name):
        print("A student with this name already exists.")
        return

    marks = [
        get_marks("English"),
        get_marks("Maths"),
        get_marks("Science"),
    ]
    percentage = calculate_percentage(marks)
    student = {
        "name": name,
        "english": marks[0],
        "maths": marks[1],
        "science": marks[2],
        "total": round(sum(marks), 2),
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "status": calculate_status(percentage),
    }
    students.append(student)
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n--- STUDENT RECORDS ---")
    for number, student in enumerate(students, start=1):
        print(
            f"{number}. {student['name']} | "
            f"English: {student['english']} | Maths: {student['maths']} | "
            f"Science: {student['science']} | Total: {student['total']} | "
            f"Percentage: {student['percentage']}% | "
            f"Grade: {student['grade']} | Status: {student['status']}"
        )


def search_student(students):
    query = input("Enter full or partial student name: ").strip().casefold()
    if not query:
        print("Please enter a name.")
        return
    matches = [s for s in students if query in s["name"].casefold()]
    if not matches:
        print("Student not found.")
        return
    for student in matches:
        print(student)


def update_student(students):
    name = input("Student name to update: ").strip()
    student = find_student(students, name)
    if not student:
        print("Student not found.")
        return

    print(f"Updating marks for {student['name']}.")
    student["english"] = get_marks("English")
    student["maths"] = get_marks("Maths")
    student["science"] = get_marks("Science")
    marks = [student["english"], student["maths"], student["science"]]
    percentage = calculate_percentage(marks)
    student["total"] = round(sum(marks), 2)
    student["percentage"] = percentage
    student["grade"] = calculate_grade(percentage)
    student["status"] = calculate_status(percentage)
    save_students(students)
    print("Student record updated successfully.")


def delete_student(students):
    name = input("Student name to delete: ").strip()
    student = find_student(students, name)
    if not student:
        print("Student not found.")
        return

    print(f"Selected student: {student['name']}")
    confirm = input("Are you sure? (yes/no): ").strip().casefold()
    if confirm == "yes":
        students.remove(student)
        save_students(students)
        print("Student deleted.")
    else:
        print("Deletion cancelled.")


def export_csv(students):
    if not students:
        print("No student records to export.")
        return
    fields = [
        "name", "english", "maths", "science",
        "total", "percentage", "grade", "status",
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)
    print(f"Export complete: {CSV_FILE}")


def performance_report(students):
    if not students:
        print("No student records.")
        return
    percentages = [s["percentage"] for s in students]
    highest = max(percentages)
    lowest = min(percentages)
    average = round(sum(percentages) / len(percentages), 2)
    print("\n--- CLASS PERFORMANCE REPORT ---")
    print("Total students:", len(students))
    print("Highest percentage:", highest)
    print("Lowest percentage:", lowest)
    print("Class average:", average)
    print("Top student(s):")
    for student in students:
        if student["percentage"] == highest:
            print(f"- {student['name']} ({student['percentage']}%)")


def student_ranking(students):
    if not students:
        print("No student records.")
        return
    ranked = sorted(students, key=lambda item: item["percentage"], reverse=True)
    print("\n--- STUDENT RANKING ---")
    for position, student in enumerate(ranked, start=1):
        print(f"{position}. {student['name']} - {student['percentage']}% ({student['grade']})")


def pass_fail_report(students):
    if not students:
        print("No student records.")
        return
    passed = sum(1 for student in students if student["status"] == "Pass")
    failed = len(students) - passed
    print("\n--- PASS / FAIL REPORT ---")
    print("Total students:", len(students))
    print("Passed:", passed)
    print("Failed:", failed)


def show_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Delete student")
    print("5. Update student marks")
    print("6. Export CSV")
    print("7. Performance report")
    print("8. Student ranking")
    print("9. Pass / Fail report")
    print("10. Exit")


def main():
    students = load_students()
    while True:
        show_menu()
        choice = input("Choose an option (1-10): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            update_student(students)
        elif choice == "6":
            export_csv(students)
        elif choice == "7":
            performance_report(students)
        elif choice == "8":
            student_ranking(students)
        elif choice == "9":
            pass_fail_report(students)
        elif choice == "10":
            print("Thank you for using Student Management System.")
            break
        else:
            print("Invalid choice. Please choose 1-10.")


if __name__ == "__main__":
    main()
