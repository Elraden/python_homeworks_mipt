from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID

import uuid
from datetime import datetime

from .base import Base

class User(Base):
	__tablename__ = "users"

	id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
	username = Column(String, unique=True, nullable=False)
	password_hash = Column(String, nullable=True)

	refresh_token = Column(String, nullable=True)
	refresh_expire = Column(DateTime, nullable=True)
