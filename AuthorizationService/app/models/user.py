from typing import Optional
from sqlalchemy import BigInteger, Boolean, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from pydantic import BaseModel, ConfigDict

Base = declarative_base()

# SQLAlchemy ORM модель (БД)
class UserORM(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    chat_id = Column(BigInteger, unique=True, index=True)
    name = Column(String)
    username = Column(String, unique=True, index=True)
    is_deleted = Column(Boolean, default=False)

# Pydantic модели (API)
class UserCreate(BaseModel):
    chat_id: int
    name: Optional[str] = None
    username: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    chat_id: int
    name: Optional[str]
    username: Optional[str]
    is_deleted: bool
    model_config = ConfigDict(from_attributes=True)
