from sqlalchemy import Column, Integer, String, DateTime, func, UniqueConstraint
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("email"),
        UniqueConstraint("user_id"),
        UniqueConstraint("nick_name"),
        {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4"},
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(50), unique=True, index=True, nullable=False)     # 아이디
    name = Column(String(50), nullable=False)
    nick_name = Column(String(50), unique=True, index=True, nullable=False)
    # utf8mb4 인덱스 안전빵 191 권장 (유니크/인덱스 걸릴 컬럼)
    email = Column(String(191), unique=True, index=True, nullable=False)
    phone = Column(String(20), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
