import json


def add_student(students, name):
    """Add a new student with an empty grade list."""
    name = name.strip()
    if not name:
        print("Error: name cannot be empty.")
        return

    if name in students:
        print(f"Student {name} already exists.")
        return

    students[name] = []
    print(f"Added student {name}.")


def add_grade(students, name, grade):
    """Add a grade (0-100) to an existing student."""
    name = name.strip()
    if name not in students:
        print(f"Error: student {name} does not exist.")
        return

    if not (0 <= grade <= 100):
        print("Error: grade must be between 0 and 100.")
        return

    students[name].append(grade)
    print(f"Added grade {grade} for {name}.")


def average(students, name):
    """Return the average grade for a student, or None if not possible."""
    name = name.strip()
    if name not in students:
        print(f"Error: student {name} does not exist.")
        return None

    grades = students[name]
    if len(grades) == 0:
        print(f"{name} has no grades yet.")
        return None

    return sum(grades) / len(grades)


def save_to_file(students, filename):
    """Save students dict to a JSON file."""
    filename = filename.strip()
    if not filename:
        print("Error: filename cannot be empty.")
        return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=2)
        print(f"Saved to {filename}.")
    except OSError as e:
        print(f"Error saving file: {e}")


def load_from_file(filename):
    """Load students dict from a JSON file. Returns dict or None if failed."""
    filename = filename.strip()
    if not filename:
        print("Error: filename cannot be empty.")
        return None

    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Basic validation: must be dict of name -> list of grades
        if not isinstance(data, dict):
            print("Error: file data is not a dictionary.")
            return None

        cleaned = {}
        for name, grades in data.items():
            if not isinstance(name, str) or not isinstance(grades, list):
                continue

            valid_grades = []
            for g in grades:
                # allow int/float, store as int if it is whole
                if isinstance(g, (int, float)) and 0 <= g <= 100:
                    valid_grades.append(int(g) if int(g) == g else float(g))
            cleaned[name] = valid_grades

        print(f"Loaded from {filename}.")
        return cleaned

    except FileNotFoundError:
        print("Error: file does not exist.")
        return None
    except json.JSONDecodeError:
        print("Error: file is not valid JSON.")
        return None
    except OSError as e:
        print(f"Error loading file: {e}")
        return None


def show_all_students(students):
    """Print all students and their grades."""
    if not students:
        print("No students yet.")
        return

    print("\nAll students:")
    for name in sorted(students.keys()):
        grades = students[name]
        if grades:
            avg = sum(grades) / len(grades)
            print(f"- {name}: grades={grades} | avg={avg:.1f}")
        else:
            print(f"- {name}: grades=[] | avg=N/A")


def prompt_int(prompt):
    """Prompt until user enters an integer (or returns None on blank)."""
    text = input(prompt).strip()
    if text == "":
        return None
    try:
        return int(text)
    except ValueError:
        return "INVALID"


def main():
    students = {}

    while True:
        print("\nWelcome to Grade Manager!")
        print("1. Add student")
        print("2. Add grade")
        print("3. Show average for student")
        print("4. Show all students")
        print("5. Save to file")
        print("6. Load from file")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter name: ")
            add_student(students, name)

        elif choice == "2":
            name = input("Enter name: ")
            grade_val = prompt_int("Enter grade (0-100): ")
            if grade_val is None:
                print("Cancelled (no grade entered).")
            elif grade_val == "INVALID":
                print("Error: grade must be a number.")
            else:
                add_grade(students, name, grade_val)

        elif choice == "3":
            name = input("Enter name: ")
            avg = average(students, name)
            if avg is not None:
                print(f"Average for {name.strip()}: {avg:.1f}")

        elif choice == "4":
            show_all_students(students)

        elif choice == "5":
            filename = input("Enter filename (e.g., students.json): ")
            save_to_file(students, filename)

        elif choice == "6":
            filename = input("Enter filename (e.g., students.json): ")
            loaded = load_from_file(filename)
            if loaded is not None:
                students = loaded  # replace current data

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-7.")


if __name__ == "__main__":
    main()
