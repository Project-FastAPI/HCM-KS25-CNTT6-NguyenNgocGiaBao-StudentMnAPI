from fastapi import APIRouter, Depends, status, Form
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.db.database import get_db
from app.services import user_service
from app.core.security import create_access_token

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)

@router.post("/register/form", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(
    email: str = Form(..., description="Email của người dùng"),
    password: str = Form(..., description="Mật khẩu"),
    full_name: str = Form(..., description="Họ và tên"),
    db: Session = Depends(get_db)
):
    user_data = UserCreate(email=email, password=password, full_name=full_name)
    new_user = user_service.create_user(db=db, user_data=user_data)
    return new_user

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_json(user_data: UserCreate, db: Session = Depends(get_db)):
    new_user = user_service.create_user(db=db, user_data=user_data)
    return new_user

@router.post("/login", status_code=status.HTTP_200_OK)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = user_service.authenticate_user(db=db, user_data=user_data)

    # Role giờ là chuỗi, gọi trực tiếp user.role (không dùng user.role.name nữa)
    role_name = user.role

    access_token = create_access_token(data={"sub": user.email, "id": user.id, "role": role_name})

    return {
        "message": "Đăng nhập thành công",
        "access_token": access_token,
        "token_type": "bearer",
        "data": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": role_name,
            "is_active": user.is_active,
            "created_at": user.created_at
        }
    }