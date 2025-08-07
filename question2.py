# Initialize empty dictionary
student_grades = {}

while True:
    print("\nChoose an option:")
    print("1. Add a new student and grade")
    print("2. Update existing student grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        student_grades[name] = grade
        print(f"{name} added with grade {grade}.")

    elif choice == '2':
        name = input("Enter student name to update: ")
        if name in student_grades:
            grade = input("Enter new grade: ")
            student_grades[name] = grade
            print(f"{name}'s grade updated to {grade}.")
        else:
            print("Student not found.")

    elif choice == '3':
        if student_grades:
            print("\nStudent Grades:")
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")
        else:
            print("No student records found.")

    elif choice == '4':
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please enter 1-4.")
