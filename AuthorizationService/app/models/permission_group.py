from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

user_permission_group = Table(
    'user_permission_group',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('auth.users.id', ondelete='CASCADE'), primary_key=True),
    Column('group_id', Integer, ForeignKey('auth.permission_group.id', ondelete='CASCADE'), primary_key=True),
    schema='auth'
)

permission_group_permissions = Table(
    'permission_group_permissions',
    Base.metadata,
    Column('permission_group_id', Integer, ForeignKey('auth.permission_group.id'), primary_key=True),
    Column('permission_name_id', Integer, ForeignKey('auth.permissions_name.id'), primary_key=True),
    schema='auth'
)


class PermissionGroup(Base):
    __tablename__ = "permission_group"
    __table_args__ = {'schema': 'auth'}

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)

    users = relationship(
        "User",
        secondary=user_permission_group,
        back_populates="permission_groups"
    )
    permissions = relationship(
        "PermissionName",
        secondary=permission_group_permissions,
        back_populates="permission_groups"
    )