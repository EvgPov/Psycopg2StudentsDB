from models.student import Student

class StudentService:
    def __init__(self, repository):
        self.repository = repository

    def create_student(self, name, email, score=0):
        # проверка уникальности
        if self.repository.get_by_email(email):
            raise ValueError(f"Student with email {email} already exists")

        student = Student(name=name, email=email, score=score, id=None)
        return self.repository.save_student(student)

    def get_students_with_score_above_80(self):
        return self.repository.get_score_above(80)

    def demonstrate_rollback(self):
        conn = self.repository.connection

        try:
            with conn:
                # считаем количество записей в таблице Студенты до отката
                count_before = self.repository.count_students()
                print(f"Records in the Students table before: {count_before}")

                # создаем и добавляем двух студентов
                print(f"Adding two students to the Students table")
                student1 = Student( "Rollback 1", "rb1@mail.com", 100, id=None)
                student2 = Student("Rollback 2", "rb2@mail.com", 90, id=None)

                self.repository.save_student(student1)
                self.repository.save_student(student2)
                print(student1)
                print(student2)
                print("Two students added successfully!\n")

                #  опять считаем количество записей в таблице Студенты (внутри транзакии)
                count_inside_transaction = self.repository.count_students()
                print(f"Records in the Students table inside the transaction: {count_inside_transaction}\n")
                # искусственно вызываем ошибку
                raise Exception("Simulated error")

        except Exception:
            print("Rollback executed")

        # считаем записи после отката
        count_after = self.repository.count_students()
        print(f"Records in the Students table after: {count_after}")