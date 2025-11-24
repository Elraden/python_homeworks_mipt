from typing import List, Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.student import Student


class StudentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, student: Student) -> Student:
        self.session.add(student)
        await self.session.commit()
        return student

    async def create_many(self, students: List[Student]) -> List[Student]:
        self.session.add_all(students)
        await self.session.commit()
        return students
    
    async def get_by_id(self, student_id: UUID) -> Optional[Student]:
        query = select(Student).where(Student.id == student_id)
        res = await self.session.execute(query)
        return res.scalars().first()

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Student]:
        query = select(Student).offset(skip).limit(limit)
        res = await self.session.execute(query)
        return res.scalars().all()
    
    async def get_by_faculty(self, faculty: str) -> List[Student] :
        query = select(Student).where(Student.faculty == faculty) 
        res = await self.session.execute(query)
        return res.scalars().all()
    
    async def get_unique_courses(self) -> List[str]:
        query = select(Student.course).distinct()
        res = await self.session.execute(query)
        rows = res.all()
        return [row[0] for row in rows]
    
    async def get_avg_grade_by_faculty(self, faculty: str) -> Optional[float]:
        query = select(func.avg(Student.grade)).where(Student.faculty == faculty)
        res = await self.session.execute(query)
        return res.scalar()
    
    async def get_low_grade_by_course(self, course: str):
        query = select(Student).where(
            Student.course == course,
            Student.grade < 30
        )
        result = await self.session.execute(query)
        return result.scalars().all()
    
    async def update(self, student_id: UUID, data: dict) -> Optional[Student]:
        student = await self.get_by_id(student_id)
        if not student:
            return None
        
        for field, value in data.items():
            setattr(student, field, value)
        
        await self.session.commit()
        await self.session.refresh(student)
        return student
    
    async def delete(self, student_id: UUID) -> bool:
        student = await self.get_by_id(student_id)
        if not student:
            return None
        
        await self.session.delete(student)
        await self.session.commit()
        return True