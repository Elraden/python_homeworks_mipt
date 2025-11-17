from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.config import get_session
from repositories.student_repository import StudentRepository
from schemas.student import StudentResponse, StudentCreate
from models.student import Student

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentResponse)
async def create_student(
    data: StudentCreate,
    session: AsyncSession = Depends(get_session)
):
    repo = StudentRepository(session)
    student = Student(**data.model_dump())
    return await repo.create(student)


@router.get("/faculty/{faculty}", response_model=list[StudentResponse])
async def get_by_faculty(
    faculty: str,
    session: AsyncSession = Depends(get_session)
):
    repo = StudentRepository(session)
    return await repo.get_by_faculty(faculty)


@router.get("/courses", response_model=list[str])
async def get_unique_courses(
    session: AsyncSession = Depends(get_session)
):
    repo = StudentRepository(session)
    return await repo.get_unique_courses()


@router.get("/faculty/{faculty}/avg-grade", response_model=float | None)
async def get_avg_grade(
    faculty: str,
    session: AsyncSession = Depends(get_session)
):
    repo = StudentRepository(session)
    return await repo.get_avg_grade_by_faculty(faculty)


@router.get("/course/{course}/low", response_model=list[StudentResponse])
async def get_low_grade_by_course(
    course: str,
    session: AsyncSession = Depends(get_session)
):
    repo = StudentRepository(session)
    return await repo.get_low_grade_by_course(course)
