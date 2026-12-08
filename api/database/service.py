from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker


engine = create_async_engine('sqlite+aiosqlite:///messanger.db',echo=True)

new_session = async_sessionmaker(bind=engine,expire_on_commit=False)

async def my_session():
    async with new_session() as session:
        yield session
AsyncSess = Annotated[AsyncSession,Depends(my_session)]