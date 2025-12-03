from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class User(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    chat_id: int = Field(..., alias="chatId")
    name: Optional[str] = None
    username: Optional[str] = None
    telegram_username: Optional[str] = None
    is_deleted: bool = Field(default=False, alias="isDeleted")