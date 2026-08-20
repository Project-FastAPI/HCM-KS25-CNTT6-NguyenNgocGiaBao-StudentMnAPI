from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.database import engine, Base
from app.routers import auth, users
# from app.routers import attachment  # Tạm ẩn, sẽ dùng ở Tiết 4 (Upload minh chứng)
from app.models.user import User
from app.models.club import Club, ClubMember
from app.models.activity import ClubActivity

app = FastAPI(
    title="Student Club Management API",
    description="Hệ thống quản lý câu lạc bộ sinh viên",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,  # Lấy danh sách từ file .env
    allow_credentials=True,
    allow_methods=["*"],                     # Cho phép tất cả các HTTP method (GET, POST, PUT, DELETE...)
    allow_headers=["*"],                     # Cho phép tất cả các headers
)

app.include_router(auth.router)

app.include_router(users.router)

@app.get("/")
def root():
    return {
        "message": "Chào mừng đến với Student Club Management API.", 
        "docs_url": "Hãy truy cập /docs để xem tài liệu Swagger UI."
    }