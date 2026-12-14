from sqlalchemy.orm import Session
from models.product import ProductModel
from schemas.product_schema import ProductCreate
from fastapi import HTTPException, status
from core.config import EXPIRY_WARNING_DAYS
import datetime


class InventoryService:
    @staticmethod
    def register_product(db: Session, product_data: ProductCreate):
        # التحقق من عدم تكرار الـ SKU
        existing = db.query(ProductModel).filter(ProductModel.sku == product_data.sku).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="المنتج بهذا الرمز مسجل مسبقاً في النظام."
            )

        db_product = ProductModel(
            sku=product_data.sku,
            name=product_data.name,
            category=product_data.category,
            quantity=product_data.quantity,
            max_temperature=product_data.max_temperature,
            expiry_date=product_data.expiry_date
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def list_products(db: Session):
        return db.query(ProductModel).all()

    @staticmethod
    def get_product(db: Session, product_id: int):
        product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود.")
        return product

    @staticmethod
    def audit_storage_conditions(db: Session, product_id: int, current_temp: float):
        product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود.")

        # محاكاة مسار عمل فحص الجودة (Workflow Evaluation)
        if current_temp > product.max_temperature:
            return {
                "status": "ALERT",
                "message": f"تحذير هندسي: تجاوزت درجة الحرارة الحد المسموح للمنتج {product.name}!",
                "current_temp": current_temp,
                "max_allowed": product.max_temperature
            }
        return {
            "status": "NORMAL",
            "message": "حالة التخزين مطابقة للمعايير القياسية.",
            "current_temp": current_temp
        }

    @staticmethod
    def spoilage_report(db: Session):
        """تقرير التلف التلقائي: المنتجات المنتهية والقريبة من الانتهاء."""
        now = datetime.datetime.utcnow()
        warning_limit = now + datetime.timedelta(days=EXPIRY_WARNING_DAYS)
        expired, expiring_soon = [], []
        for product in db.query(ProductModel).all():
            item = {"id": product.id, "sku": product.sku, "name": product.name,
                    "quantity": product.quantity,
                    "expiry_date": product.expiry_date.isoformat()}
            if product.expiry_date < now:
                expired.append(item)
            elif product.expiry_date <= warning_limit:
                expiring_soon.append(item)
        return {
            "generated_at": now.isoformat(),
            "expired_count": len(expired),
            "expiring_soon_count": len(expiring_soon),
            "expired_products": expired,
            "expiring_soon_products": expiring_soon,
            "message": "تقرير التلف التلقائي: راجع المنتجات المنتهية وتخلّص منها، وحرّك القريبة من الانتهاء أولاً."
        }
