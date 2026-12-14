from pydantic import BaseModel, Field, field_validator
from core.config import ALLOWED_ROLES


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str
    password: str = Field(..., min_length=6)
    role: str = "worker"

    @field_validator("email")
    @classmethod
    def email_must_contain_at(cls, v):
        if "@" not in v or "." not in v.split("@")[-1]:
            raise ValueError("البريد الإلكتروني غير صحيح")
        return v

    @field_validator("role")
    @classmethod
    def role_must_be_allowed(cls, v):
        if v not in ALLOWED_ROLES:
            raise ValueError(f"الدور غير مسموح، الأدوار المتاحة: {', '.join(ALLOWED_ROLES)}")
        return v


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: str
    is_active: bool

    class Config:
        from_attributes = True
