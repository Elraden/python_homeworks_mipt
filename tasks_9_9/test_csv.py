import asyncio

from app.database.config import async_session_maker
from app.repositories.student_repository import StudentRepository
from app.services.csv_loader import load_from_csv

async def run():
    async with async_session_maker() as session:
        repo = StudentRepository(session)
        await load_from_csv(repo, "students.csv")


if __name__ == "__main__":
    asyncio.run(run())
