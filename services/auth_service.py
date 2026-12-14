import hashlib
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.user import UserModel
from schemas.user_schema import UserCreate, UserLogin


def hash_password(password: str) -> str:
    """تشفير كلمة المرور قبل حفظها، لا تُحفظ كنص صريح أبداً."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


class AuthService:
    @staticmethod
    def register_user(db: Session, user_data: UserCreate):
        existing = db.query(UserModel).filter(
            (UserModel.username == user_data.username) |
            (UserModel.email == user_data.email)
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="اسم المستخدم أو البريد الإلكتروني مسجل مسبقاً في النظام."
            )
        db_user = UserModel(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
            role=user_data.role,
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def login(db: Session, credentials: UserLogin):
        user = db.query(UserModel).filter(
            UserModel.username == credentials.username).first()
        if not user or user.hashed_password != hash_password(credentials.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="اسم المستخدم أو كلمة المرور غير صحيحة."
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="هذا الحساب موقوف، راجع مدير النظام."
            )
        return {"message": f"تم تسجيل الدخول بنجاح، مرحباً {user.username}",
                "username": user.username, "role": user.role}

    @staticmethod
    def require_role(role: str, allowed_roles):
        """التحقق من الصلاحية RBAC: هل دور المستخدم مسموح له بهذه العملية؟"""
        if role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"ليست لديك صلاحية لتنفيذ هذه العملية. الأدوار المسموحة: {', '.join(allowed_roles)}"
            )
        return True

    @staticmethod
    def list_users(db: Session, requester_role: str):
        AuthService.require_role(requester_role, ("admin",))
        return db.query(UserModel).all()
