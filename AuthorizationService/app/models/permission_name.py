from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class PermissionName(Base):
    __tablename__ = "permissions_name"
    __table_args__ = {'schema': 'auth'}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    group_id = Column(Integer, ForeignKey('auth.permission_group.id'), nullable=True)

    # Relationships
    permission_groups = relationship(
        "PermissionGroup",
        secondary="auth.permission_group_permissions",
        back_populates="permissions"
    )
