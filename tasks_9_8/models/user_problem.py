from pydantic import BaseModel, EmailStr, field_validator
from datetime import date, datetime
from .reason import Reason
import re

class UserProblem(BaseModel):
    last_name: str
    first_name: str
    birth: date
    phone: str
    email: EmailStr
    reasons: list[Reason]
    detected_at: datetime

    @field_validator("last_name", "first_name")
    def validate_name(cls, value):
        if not re.fullmatch(r"[А-ЯЁ][а-яё]+", value):
            raise ValueError("В имени и фамилии могут быть только символы кириллицы. " \
            "Первая буква заглавная")
        return value
    
    @field_validator("phone")
    def validate_phone(cls, value):
        if not re.fullmatch(r"\+7\d{10}", value):
            raise ValueError("Номер телефона должен быть в формате: +7XXXXXXXXXX")
        return value