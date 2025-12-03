from sqlalchemy import Column, Integer, String, Boolean, BigInteger
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    __table_args__ = {'schema': 'auth'}

    id = Column(Integer, primary_key=True, index=True)
    chat_id = Column(BigInteger, unique=True, index=True, nullable=False)
    name = Column(String, index=True, nullable=True)
    username = Column(String, index=True, nullable=True)
    telegram_username = Column(String, nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False)

    # Relationships
    permission_groups = relationship(
        "PermissionGroup",
        secondary="auth.user_permission_group",
        back_populates="users"
    )