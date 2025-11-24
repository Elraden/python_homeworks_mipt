from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional

from app.models.user import User

class UserRepository:
	def __init__(self, session: AsyncSession):
		self.session = session
	
	async def get_by_username(self, username: str) -> Optional[User]:
		query = select(User).where(User.username == username)
		result = await self.session.execute(query)
		return result.scalar_one_or_none()
	
	async def get_by_refresh_token(self, token: str) -> Optional[User]:
		query = select(User).where(User.refresh_token == token)
		result = await self.session.execute(query)
		return result.scalar_one_or_none()
	
	async def create(self, user: User) -> User:
		self.session.add(user)
		await self.session.commit()
		await self.session.refresh(user)
		return user
	
	async def save(self, user: User):
		await self.session.commit()
