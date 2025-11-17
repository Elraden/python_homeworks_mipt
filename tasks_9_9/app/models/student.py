import uuid

from sqlalchemy import Column, String, Float 
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

class Student(Base):
    __tablename__ = 'students'
    id = Column(
        UUID(as_uuid = True),
        primary_key=True,
        default=uuid.uuid4
    )
    last_name = Column(String, nullable=False)
    first_name = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    course = Column(String, nullable=False)
    grade = Column(Float, nullable=False)

