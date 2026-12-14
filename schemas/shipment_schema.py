from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional

SHIPMENT_STATUSES = ("pending", "in_transit", "delivered", "cancelled")


class ShipmentCreate(BaseModel):
    product_id: int
    destination: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0)  # كمية الشحنة أكبر من صفر
    current_temperature: Optional[float] = None


class ShipmentStatusUpdate(BaseModel):
    status: str

    @field_validator("status")
    @classmethod
    def status_must_be_valid(cls, v):
        if v not in SHIPMENT_STATUSES:
            raise ValueError(f"حالة الشحنة غير صحيحة، الحالات المتاحة: {', '.join(SHIPMENT_STATUSES)}")
        return v


class ShipmentResponse(BaseModel):
    id: int
    product_id: int
    destination: str
    quantity: int
    status: str
    current_temperature: Optional[float] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
