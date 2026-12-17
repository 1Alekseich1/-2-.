from typing import Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class Registration(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)

    @field_validator("password")
    @classmethod
    def strong(cls, v: str) -> str:
        if len(v.encode()) > 72 or not any(x.isalpha() for x in v) or not any(x.isdigit() for x in v):
            raise ValueError("Нужны буквы и цифры, не более 72 байт")
        return v


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    role: Literal["member", "librarian"]


class Refresh(BaseModel):
    refresh_token: str


class Access(BaseModel):
    access_token: str
    token_type: str = "bearer"


class Tokens(Access, Refresh):
    pass
