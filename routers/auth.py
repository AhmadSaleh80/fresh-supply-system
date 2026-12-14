from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.user_schema import UserCreate, UserLogin, UserResponse
from services.auth_service import AuthService

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """تسجيل مستخدم جديد مع تحديد دوره وصلاحياته."""
    return AuthService.register_user(db, user_data)


@router.post("/login")
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """تسجيل الدخول باسم المستخدم وكلمة المرور."""
    return AuthService.login(db, credentials)


@router.get("/users", response_model=list[UserResponse])
def list_users(x_role: str = Header(default="worker"), db: Session = Depends(get_db)):
    """قائمة المستخدمين — للمدير admin فقط (RBAC). أرسل الدور في ترويسة x-role."""
    return AuthService.list_users(db, x_role)
