from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.product_schema import ProductCreate, ProductResponse, TemperatureAuditRequest
from services.inventory_service import InventoryService

router = APIRouter()


@router.post("/products", response_model=ProductResponse, status_code=201)
def register_product(product_data: ProductCreate, db: Session = Depends(get_db)):
    """تسجيل منتج طازج جديد في المخزون."""
    return InventoryService.register_product(db, product_data)


@router.get("/products", response_model=list[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    """عرض جميع المنتجات المسجلة."""
    return InventoryService.list_products(db)


@router.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """عرض منتج واحد برقمه."""
    return InventoryService.get_product(db, product_id)


@router.post("/products/{product_id}/audit")
def audit_product(product_id: int, request: TemperatureAuditRequest,
                  db: Session = Depends(get_db)):
    """فحص درجة حرارة التخزين الحالية ومقارنتها بالحد المسموح."""
    return InventoryService.audit_storage_conditions(db, product_id, request.current_temp)


@router.get("/spoilage-report")
def spoilage_report(db: Session = Depends(get_db)):
    """تقرير التلف التلقائي للمنتجات المنتهية والقريبة من الانتهاء."""
    return InventoryService.spoilage_report(db)
