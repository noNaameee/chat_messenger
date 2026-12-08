from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column,foreign
class Base(DeclarativeBase):
    pass

class Messanger(Base):
    __tablename__ = 'messanger'
    id:Mapped[int] = mapped_column(primary_key=True)
    message:Mapped[str]
    user:Mapped[int] = mapped_column(ForeignKey('user.id'))
class User(Base):
    __tablename__ = 'user'
    id:Mapped[int] = mapped_column(primary_key=True)
    email:Mapped[str]
    password:Mapped[str]