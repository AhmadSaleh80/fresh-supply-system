from fastapi import FastAPI
from core.database import engine, Base
from routers import auth, inventory, shipments
# استيراد النماذج حتى تُنشأ جداولها في قاعدة البيانات
from models import user, product, shipment  # noqa: F401

# إنشاء جداول قاعدة البيانات عند بدء التشغيل
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FreshSupply Core Workflow System",
    description="نظام هندسي متكامل لإدارة سلاسل الإمداد والتخزين الذكي — إعداد الطالب: أحمد صالح المسلم (446127074)",
    version="1.0.0"
)

# تسجيل الـ Routers الخاصة بالنظام
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication & RBAC"])
app.include_router(inventory.router, prefix="/api/inventory", tags=["Inventory Workflow"])
app.include_router(shipments.router, prefix="/api/shipments", tags=["Logistics & Tracking"])


@app.get("/")
def read_root():
    return {"message": "مرحباً بك في نظام هندسة البرمجيات التطبيقي - FreshSupply Core",
            "student": "أحمد صالح المسلم", "training_number": "446127074"}
