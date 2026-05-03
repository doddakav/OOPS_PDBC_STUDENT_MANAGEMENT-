def add_student(name, age, dept):
    from DB_connection import DBConnection
    query = "INSERT INTO students (name, age, department) VALUES (%s, %s, %s)"
    values = (name, age, dept)
    DBConnection.cursor.execute(query, values)
    DBConnection.db_c.commit()
    print("Student added successfully.")


def view_students():
    from DB_connection import DBConnection
    query = "SELECT * FROM students"
    DBConnection.cursor.execute(query)
    students = DBConnection.cursor.fetchall()
    for student in students:
        print(student)


def update_student(student_id, name, age, dept):
    from DB_connection import DBConnection
    query = "UPDATE students SET name=%s, age=%s, department=%s WHERE student_id=%s"
    values = (name, age, dept, student_id)
    DBConnection.cursor.execute(query, values)
    DBConnection.db_c.commit()
    print("Student updated successfully.")


def delete_student(student_id):
    from DB_connection import DBConnection
    query = "DELETE FROM students WHERE student_id=%s"
    values = (student_id,)
    DBConnection.cursor.execute(query, values)
    DBConnection.db_c.commit()
    print("Student deleted successfully.")


def search_student(student_id):
    from DB_connection import DBConnection
    query = "SELECT * FROM students WHERE student_id=%s"
    values = (student_id,)
    DBConnection.cursor.execute(query, values)
    student = DBConnection.cursor.fetchone()
    if student:
        print(student)
    else:
        print("Student not found.")


def add_marks(marks):
    from DB_connection import DBConnection
    from DB_connection import DBConnection
    query = "SELECT * FROM students"
    DBConnection.cursor.execute(query)
    students = DBConnection.cursor.fetchall()
    for student in students:
        print(student)
    query = "INSERT INTO results (student_id, subject, marks) VALUES (%s, %s, %s)"
    values = (marks.student_id, marks.subject, marks.marks)
    DBConnection.cursor.execute(query, values)
    DBConnection.db_c.commit()
    print("Marks added successfully.")


def generate_grade(student_id):
    from DB_connection import DBConnection
    query = "SELECT AVG(marks) FROM results WHERE student_id=%s"
    values = (student_id,)
    DBConnection.cursor.execute(query, values)
    avg = DBConnection.cursor.fetchone()[0]

    if avg is None:
        print("No marks found")
    elif avg >= 90 and avg <= 100:
        print("Grade: A+")
    elif avg >= 80 and avg < 90:
        print("Grade: A")
    elif avg >= 70 and avg < 80:
        print("Grade: B")
    elif avg >= 60 and avg < 70:
        print("Grade: C")
    elif avg >= 50 and avg < 60:
        print("Grade: D")
    elif avg >= 40 and avg < 50:
        print("Grade: E")
    else:
        print("Grade: F")