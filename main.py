from db.connection import connection
from repository.student_repository import StudentRepository
from services.student_service import StudentService
from psycopg2 import Error, IntegrityError

def assignment_1():
    print("\n" + "-" * 100)
    print(" " * 25 + "Assignment 1. Basic Connection and CRUD Operations" + " " * 25)
    print("-" * 100)

    conn = connection()
    conn.autocommit = True

    repository = StudentRepository(conn)
    service = StudentService(repository)

    try:
        repository.create_table()

        print("-" * 70)
        print("Task 1.1: Add an email column to the Students table")
        repository.add_email_column()

        repository.clear_table()

        print("-" * 70)
        print("Task 1.2.1: Add a student with a score 0 to the Students table")

        data = [
            ("Alice Taylor", "taylor@mail.com"),
            ("Michael Douglas", "douglas@mail.com"),
            ("James Smith", "smith@mail.com"),
            ("Emily Johnson", "johnsonlas@mail.com"),
            ("William Brown", "brown@mail.com"),
        ]
        students = [service.create_student(name, email) for name, email in data]
        for student in students:
            print(student)

        print("-" * 70)
        print("Task 1.2.2: Adding students with different scores to the Students table")
        data = [
            ("Bob Wilson", "wilson@mail.com", 95),
            ("Charlie Queen", "queen@mail.com", 72),
            ("Diana Prince", "prince@mail.com", 88),
            ("Olivia Davis", "davis@mail.com", 91),
            ("Benjamin Anderson", "anderson@mail.com", 100),
        ]
        students = [service.create_student(name, email, score) for name, email, score in data]
        for student in students:
            print(student)

        print("-" * 70)
        print("Task 1.3: A selection of students with score above 80")
        students = service.get_students_with_score_above_80()
        for student in students:
            print(student)

        print("-" * 70)
        print("Task 1.4: Demonstrate transaction rollback")
        service.demonstrate_rollback()

    finally:
        conn.close()

def assignment_2():
    print("\n" + "-" * 100)
    print(" " * 25 + "Assignment 2. Secure Queries and Error Handling" + " " * 25)
    print("-" * 100)

    connection2 = None
    cursor2 = None

    try:
        connection2 = connection()
        connection2.autocommit = False

        cursor2 = connection2.cursor()

        repository2 = StudentRepository(connection2)
        print("Task 2.1: Get student by ID")
        student = repository2.get_student_by_id(1)
        if student:
            print(student)
        else:
            print("Student not found")

        print("-" * 70)
        print("Task 2.2: Insert duplicate email (error handling)")
        # НЕ пользуемся функцией create_student, потому-что в ней обрабатывается уникальность email
        cursor2.execute(
            "INSERT INTO students (name, email, score) VALUES (%s, %s, %s)",
            ("Duplicate1", "duplicate@mail.com", 73)
        )
        cursor2.execute(
            "INSERT INTO students (name, email, score) VALUES (%s, %s, %s)",
            ("Duplicate2", "duplicate@mail.com", 68)
        )

    except IntegrityError as error:
        print("Duplicate entry:", error)
        connection2.rollback()

    else:
        print("Successfully added")
        connection2.commit()

    finally:
        cursor2.close()
        connection2.close()

    print("-" * 70)
    print("Task 2.3: transaction with 'with conn'")

    connection3 = None
    cursor3 = None

    try:
        connection3 = connection()
        connection3.autocommit = False

        cursor3 = connection3.cursor()

        cursor3.execute(
            "INSERT INTO students (name, email, score) VALUES (%s, %s, %s)",
            ("With Block User", "withblock@mail.com", 85)
        )

        print("Request completed")

    except IntegrityError as error:
        print("Duplicate entry:", error)
        if connection3:
            connection3.rollback()
        else:
            print("Transaction rolled back")

    except Error as error:
        print("Database error:", error)
        if connection3:
            connection3.rollback()
        else:
            print("Transaction rolled back")
    else:
        if connection3:
            connection3.commit()
            print("Transaction successfully committed")

    finally:
        if cursor3:
            cursor3.close()
        if connection3:
            connection3.close()
        print("Cursor and connection is closed")

def assignment_3():
    print("\n" + "-" * 100)
    print(" " * 25 + "Assignment 3. JSON and binary data" + " " * 25)
    print("-" * 100)

    conn = connection()
    conn.autocommit = True

    repository = StudentRepository(conn)
    service = StudentService(repository)

    try:
        print("Task 3.1: Add an 'extra_info' column of type JSONB with dictionary'\n")
        # создаем студента
        print("Create a student")
        student = service.create_student("David Norton", "norton@mail.com", 70)
        print(student)

        # добавялем колонки
        repository.add_extra_info_column()

        # добавляем словарь в extra_info
        student = repository.update_extra_info(student.id, "IT-1", "chess")
        print(student)

        print("-" * 70)
        print("Task 3.2: Students whose extra_info->>'hobby' = 'chess'")
        chess_players = repository.get_students_with_hobby("chess")
        for player in chess_players:
            print(player)

        print("-" * 70)
        print("Task 3.3: Work with bytea")
        # добавляем колонку для файла с типом BYTEA
        repository.add_file_column()
        # сохраняем данные из файла в колонке таблицы
        repository.save_file_data(student.id, "test.txt")
        # читаем содержимое из колонки таблица и записываем в out.txt
        repository.read_file_data(student.id, "out.txt")

        # сравнение содержимого файлов
        with open("test.txt", "r", encoding="utf-8") as file1,\
            open("out.txt", "r", encoding="utf-8") as file2:

            print(f"'test.txt' = 'out.txt': {file1.read() == file2.read()}")

    except Error as error:
        print("Database error:", error)

def assignment_4():
    print("\n" + "-" * 100)
    print(" " * 25 + "Assignment 4. COPY" + " " * 25)
    print("-" * 100)

    conn = connection()
    conn.autocommit = True

    repository = StudentRepository(conn)

    try:
        repository.clear_table()
        print("Task 4.1: Generate CSV and COPY from CSV\n")
        repository.generate_csv("students.csv", 1000)
        repository.copy_from_csv("students.csv")

        print("\nTask 4.2: Performance test\n")
        repository.insert_loop(10000)
        repository.clear_table()
        repository.insert_execute_values(10000)

        print("\nExport students (grade > 75) to CSV with COPY")
        repository.copy_to_csv_above_score("top_students.csv", 75)

    finally:
        conn.close()

def main():
    assignment_1()
    assignment_2()
    assignment_3()
    assignment_4()

if __name__ == "__main__":
    main()