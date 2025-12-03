from pydantic import BaseModel, ConfigDict


class PermissionGroup(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str