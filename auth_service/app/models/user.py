from sqlalchemy import String, Date
from sqlalchemy.orm import Mapped, mapped_column
from ..db.base import Base
import datetime


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    surname: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    date_of_birth: Mapped[datetime.date] = mapped_column(Date)
    hashed_password: Mapped[str] = mapped_column(String(255))
