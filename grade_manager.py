def add_student(students, name):
    if name in students:
        print(f"Student {name} already exists.")
        return
    students[name] = []
    print(f"Added student {name}.")
    
def add_grade(students, name, grade):
    if name not in students:
        print(f"Error: student {name} does not exist.")
        return

    if not (0 <= grade <= 100):
        print("Error: grade must be between 0 and 100.")
        return

    students[name].append(grade)
    print(f"Added grade {grade} for {name}.")
    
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
            name = input("Enter name: ").strip()
            add_student(students, name)
            
        elif choice == "2":
            name = input("Enter name: ").strip()
            grade_text = input("Enter grade (0-100): ").strip()
            try:
                grade = int(grade_text)
            except ValueError:
                print("Error: grade must be a number.")
                continue
            add_grade(students, name, grade)
        
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Not implemented yet.")
            
if __name__ == "__main__":
    main()