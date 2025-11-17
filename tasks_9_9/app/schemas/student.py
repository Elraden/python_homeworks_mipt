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

class StudentResponse(StudentBase):
    id: UUID

    class Config:
        from_attributes = True
