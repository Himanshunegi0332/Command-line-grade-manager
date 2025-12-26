def add_student(students, name):
    if name in students:
        print(f"Student {name} already exists.")
        return
    students[name] = []
    print(f"Added student {name}.")
    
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
        
        if choice == "7":
            print("Goodbye!")
            break
        else:
            print("Not implemented yet.")
            
if __name__ == "__main__":
    main()