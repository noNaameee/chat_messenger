from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase):
    pass

class Messanger(Base):
    __tablename__ = 'messanger'
    id:Mapped[int] = mapped_column(primary_key=True)
    message:Mapped[str]