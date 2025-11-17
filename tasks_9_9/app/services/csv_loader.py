import csv
from app.models.student import Student
from app.repositories.student_repository import StudentRepository

async def load_from_csv(repository: StudentRepository, filename: str):
    students = []

    with open(filename, encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            students.append(
                Student(
                    last_name = row['Фамилия'],
                    first_name = row['Имя'],
                    faculty = row['Факультет'],
                    course = row['Курс'],
                    grade = float(row['Оценка'])
                )
            )
    
    await repository.create_many(students)