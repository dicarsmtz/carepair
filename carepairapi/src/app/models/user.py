

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .base_model import BaseModel


class User(BaseModel):
  __tablename__ = 'users'

  first_name: Mapped[str] = mapped_column(String(100))
  last_name:  Mapped[str] = mapped_column(String(100))
  email:      Mapped[str] = mapped_column(unique=True)
  password:   Mapped[str] = mapped_column()
