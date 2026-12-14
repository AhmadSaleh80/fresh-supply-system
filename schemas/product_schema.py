from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ProductCreate(BaseModel):
    sku: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    quantity: int = Field(default=0, ge=0)  # الكمية لا تكون سالبة
    max_temperature: float
    expiry_date: datetime


class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    category: str
    quantity: int
    max_temperature: float
    expiry_date: datetime
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TemperatureAuditRequest(BaseModel):
    current_temp: float
