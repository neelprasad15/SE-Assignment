students = [
    {"name": "Priya", "mark": 64},
    {"name": "John", "mark": 72},
    {"name": "Mary", "mark": 54},
    {"name": "Raj", "mark": 86},
    {"name": "Saleem", "mark": 92}
]
print(__name__)

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

#Student Grade
def show_results():
    print(f"{'Name':<10} {'Mark':<10} {'Grade':<10}")

    if not students:
        print("No record found add student record")
        return
    
    for stu in students:
        grade = get_grade(stu['mark'])
        print(f"{stu['name']:<10} {stu['mark']:<10} {grade:<10}")

    #Metrics
    Marks = [stu['mark'] for stu in students]
    Average = sum(Marks) // len(Marks)
    Highest = max(Marks)
    Lowest = min(Marks)

    print(f"Average = {Average} Highest = {Highest} Lowest = {Lowest}")


def add_student():
    name = input("Enter student name: ").strip()
    
    if not name:
        print("[Error]: Student name cannot be empty.")
        return
    
    try:
        mark = int(input("Enter student mark (0-100): "))
        if mark < 0  or mark > 100:
            print("Error: Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input! Please enter a numeric mark.")
        return

    students.append({"name": name, "mark": mark})
    print(f"Successfully added {name}!")


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Quit")

        try:
            choice = int(input("Enter your choice (1-3): "))
        except ValueError:
            print("Invalid input! Please enter 1, 2, or 3.")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            show_results()
        elif choice == 3:
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()

# Python sets a special variable named __name__ for each module.
# If you run this file directly, Python sets __name__ to "__main__".
# The condition is true, so Python calls main(), which starts the menu.
# If another file imports this module, __name__ is set to the module’s name instead (for example, "grade_manager").
# Then the condition is false, so main() doesn’t run just because the file was imported.