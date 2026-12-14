from sqlalchemy import Column, Integer, String, Boolean, DateTime
from core.database import Base
import datetime


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    # الدور يحدد الصلاحيات: admin / manager / worker
    role = Column(String, nullable=False, default="worker")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
