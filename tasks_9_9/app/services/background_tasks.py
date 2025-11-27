from app.repositories.student_repository import StudentRepository
from app.services.csv_loader import load_from_csv

async def background_import_csv(session, filename: str):
    repo = StudentRepository(session)
    await load_from_csv(repo, filename)

async def background_delete_list(session, ids: list[str]):
    repo = StudentRepository(session)
    for student_id in ids:
        await repo.delete(student_id)
