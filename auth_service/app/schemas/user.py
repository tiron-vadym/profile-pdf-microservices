from pydantic import BaseModel, EmailStr
import datetime


class UserCreate(BaseModel):
    name: str
    surname: str
    email: EmailStr
    date_of_birth: datetime.date
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str
