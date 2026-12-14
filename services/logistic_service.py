from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.shipment import ShipmentModel
from models.product import ProductModel
from schemas.shipment_schema import ShipmentCreate

# انتقالات حالة الشحنة المسموحة في مسار العمل
ALLOWED_TRANSITIONS = {
    "pending": ("in_transit", "cancelled"),
    "in_transit": ("delivered", "cancelled"),
    "delivered": (),
    "cancelled": (),
}


class LogisticService:
    @staticmethod
    def create_shipment(db: Session, shipment_data: ShipmentCreate):
        product = db.query(ProductModel).filter(
            ProductModel.id == shipment_data.product_id).first()
        if not product:
            raise HTTPException(status_code=404,
                                detail="المنتج المطلوب شحنه غير موجود في المخزون.")
        if shipment_data.quantity > product.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"الكمية المطلوبة أكبر من المتوفر في المخزون. المتوفر: {product.quantity}"
            )
        # خصم الكمية المشحونة من المخزون
        product.quantity -= shipment_data.quantity
        db_shipment = ShipmentModel(
            product_id=shipment_data.product_id,
            destination=shipment_data.destination,
            quantity=shipment_data.quantity,
            current_temperature=shipment_data.current_temperature,
            status="pending",
        )
        db.add(db_shipment)
        db.commit()
        db.refresh(db_shipment)
        return db_shipment

    @staticmethod
    def track_shipment(db: Session, shipment_id: int):
        shipment = db.query(ShipmentModel).filter(
            ShipmentModel.id == shipment_id).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة.")
        return shipment

    @staticmethod
    def list_shipments(db: Session):
        return db.query(ShipmentModel).all()

    @staticmethod
    def update_status(db: Session, shipment_id: int, new_status: str):
        shipment = LogisticService.track_shipment(db, shipment_id)
        if new_status not in ALLOWED_TRANSITIONS.get(shipment.status, ()):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"لا يمكن الانتقال من حالة {shipment.status} إلى {new_status}."
            )
        shipment.status = new_status
        db.commit()
        db.refresh(shipment)
        return shipment
