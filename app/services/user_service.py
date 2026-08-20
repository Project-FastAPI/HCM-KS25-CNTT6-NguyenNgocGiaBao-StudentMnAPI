from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.core.security import hash_password, verify_password

def create_user(db: Session, user_data: UserCreate):
    # 1. Kiểm tra email tồn tại
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại"
        )

    # 2. Băm mật khẩu
    hashed_pwd = hash_password(user_data.password)

    # 3. Tạo User model instance mới (mặc định role là USER)
    new_user = User(
        email=user_data.email,
        full_name=user_data.full_name,
        password_hash=hashed_pwd,
        role="USER" 
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def authenticate_user(db: Session, user_data: UserLogin):
    user = db.query(User).filter(User.email == user_data.email).first()

    # 2. Kiểm tra với cột password_hash mới
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email hoặc mật khẩu không chính xác"
        )

    return user