while True:
    print("STUDENT MANAGEMENT SYSTEM")
    print("1. ADD STUDENT")
    print("2. VIEW STUDENTS")
    print("3. UPDATE STUDENT")
    print("4. DELETE STUDENT")
    print("5. SEARCH STUDENT")
    print("6. ADD MARKS")
    print("7. GENERATE GRADE")
    print("8. EXIT")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        from operations import add_student
        name = input("Name: ")
        age = int(input("Age: "))
        dept = input("Department: ")
        add_student(name, age, dept)

    elif choice == 2:
        from operations import view_students
        view_students()

    elif choice == 3:
        from operations import update_student
        student_id = int(input("Enter student id to update: "))
        name = input("Name: ")
        age = int(input("Age: "))
        dept = input("Department: ")
        update_student(student_id, name, age, dept)

    elif choice == 4:
        from operations import delete_student
        student_id = int(input("Enter student id to delete: "))
        delete_student(student_id)

    elif choice == 5:
        from operations import search_student
        student_id = int(input("Enter student id to search: "))
        search_student(student_id)

    elif choice == 6:
        from operations import add_marks
        from marks import Marks
        student_id = int(input("Student ID: "))
        subject = input("Subject: ")
        marks = int(input("Marks: "))
        m = Marks(student_id, subject, marks)
        add_marks(m)

    elif choice == 7:
        from operations import generate_grade
        student_id = int(input("Enter student id to generate grade: "))
        generate_grade(student_id)

    elif choice == 8:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please try again.")
    exist = int(input("Do you want to continue? (1 for yes, 0 for no): "))
    if exist == 0:
        print("Exiting...")
        break
    