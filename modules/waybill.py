from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(100), unique=True, nullable=False, index=True)
    shipping_status = Column(String(50), nullable=False)
    
    # Khóa ngoại unique=True đảm bảo tính độc bản của quan hệ 1-1
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True, nullable=False)

    # Quan hệ 1-1 ngược lại Package
    package = relationship("Package", back_populates="waybill")