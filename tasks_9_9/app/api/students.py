from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from pathlib import Path

from app.database.config import get_session
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentResponse, StudentCreate, StudentUpdate
from app.models.student import Student
from app.api.deps import get_current_user
from app.services.background_tasks import background_import_csv, background_delete_list
from app.services.cache_decorator import cache


router = APIRouter(prefix="/students", tags=["Students"])


@router.post(
    "/", 
    response_model=StudentResponse, 
    status_code=status.HTTP_201_CREATED,
)
async def create_student(
    data: StudentCreate,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    student = Student(**data.model_dump())
    return await repo.create(student)


@router.get("/", response_model=list[StudentResponse])
@cache(expire=120)
async def get_all_students(
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    return await repo.get_all()

@router.get("/courses", response_model=list[str])
@cache(expire=120)
async def get_unique_courses(
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    return await repo.get_unique_courses()

@router.get("/{student_id}", response_model=StudentResponse)
@cache(expire=120)
async def get_student_by_id(
    student_id: UUID,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    student = await repo.get_by_id(student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого студента нет"
        )
    return student

@router.get("/faculty/{faculty}", response_model=list[StudentResponse])
@cache(expire=120)
async def get_by_faculty(
    faculty: str,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    return await repo.get_by_faculty(faculty)


@router.get("/faculty/{faculty}/avg-grade", response_model=float | None)
@cache(expire=120)
async def get_avg_grade(
    faculty: str,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    return await repo.get_avg_grade_by_faculty(faculty)


@router.get("/course/{course}/low", response_model=list[StudentResponse])
@cache(expire=120)
async def get_low_grade_by_course(
    course: str,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    return await repo.get_low_grade_by_course(course)


@router.put("/{student_id}", response_model=StudentResponse)
async def update_student(
    student_id: UUID,
    data: StudentUpdate,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)
    update_data = data.model_dump(exclude_unset=True)

    updated = await repo.update(student_id, update_data)

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого студента нет"
        )
    return updated


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(
    student_id: UUID,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)

    success = await repo.delete(student_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого студента нет"
        )

    return

@router.post("/import-csv")
async def import_students_from_csv(
    file_path: str,
    background: BackgroundTasks,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    if not Path(file_path).is_file():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Файл '{file_path}' не найден"
        )
    
    background.add_task(background_import_csv, session, file_path)
    return {"message": "Импорт запущен"}


@router.post("/delete-list")
async def delete_list(
    ids: list[str],
    background: BackgroundTasks,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user)
):
    repo = StudentRepository(session)

    errors = []

    for sid in ids:
        try:
            UUID(sid)
        except ValueError:
            errors.append(f"id '{sid}' не является корректным UUID")
            continue
        
        student = await repo.get_by_id(sid)
        if not student:
            errors.append(f"Студент с id '{sid}' не найден")

    if errors:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=errors
        )
        
    background.add_task(background_delete_list, session, ids)
    return {"message": "Удаление запущено"}
