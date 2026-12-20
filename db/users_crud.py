from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db.models import User


async def get_all_users(session: AsyncSession):
    stmt = select(User)
    cursor = await session.execute(stmt)
    return cursor.scalars().all()


async def get_user_by_id(session: AsyncSession, user_id: int):
    stmt = select(User).where(User.id == user_id)
    cursor = await session.execute(stmt)
    return cursor.scalars().first()


async def get_user_by_username(session: AsyncSession, username: str):
    stmt = select(User).where(User.username == username)
    cursor = await session.execute(stmt)
    return cursor.scalars().first()


async def create_user(session: AsyncSession, data):
    user = User(**data)
    session.add(user) # добавляет человека в транзакцию
    await session.commit() # сохранить человек в БД
    await session.refresh(user) # обновляем объект user данными из БД
    return user


async def update_user(session: AsyncSession, user_id: int, data):
    user = await get_user_by_id(session, user_id)
    if user:
        for key, value in data.items():
            setattr(user, key, value)
        await session.commit()
        await session.refresh(user)
    return user


async def delete_user(session: AsyncSession, user_id: int):
    user = await get_user_by_id(session, user_id)
    if user:
        await session.delete(user)
        await session.commit()
    return user
