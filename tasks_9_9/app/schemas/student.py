from pydantic import BaseModel
from uuid import UUID

class StudentBase(BaseModel):
    last_name: str
    first_name: str
    faculty: str
    course: str
    grade: float

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    last_name: str | None = None
    first_name: str | None = None
    faculty: str | None = None
    course: str | None = None
    grade: float | None = None

class StudentResponse(StudentBase):
    id: UUID

    class Config:
        from_attributes = True
