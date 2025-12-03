from pydantic import BaseModel, ConfigDict
from typing import Optional


class PermissionNameBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    group_id: Optional[int] = None