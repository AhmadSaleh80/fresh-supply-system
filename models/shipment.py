from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base
import datetime


class ShipmentModel(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    destination = Column(String, nullable=False)  # نقطة التوزيع
    quantity = Column(Integer, nullable=False)
    # حالة الشحنة: pending -> in_transit -> delivered / cancelled
    status = Column(String, nullable=False, default="pending")
    current_temperature = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow,
                        onupdate=datetime.datetime.utcnow)

    product = relationship("ProductModel")
