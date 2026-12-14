from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.shipment_schema import ShipmentCreate, ShipmentStatusUpdate, ShipmentResponse
from services.logistic_service import LogisticService

router = APIRouter()


@router.post("/", response_model=ShipmentResponse, status_code=201)
def create_shipment(shipment_data: ShipmentCreate, db: Session = Depends(get_db)):
    """إنشاء شحنة جديدة لنقطة توزيع وخصم كميتها من المخزون."""
    return LogisticService.create_shipment(db, shipment_data)


@router.get("/", response_model=list[ShipmentResponse])
def list_shipments(db: Session = Depends(get_db)):
    """عرض جميع الشحنات."""
    return LogisticService.list_shipments(db)


@router.get("/{shipment_id}", response_model=ShipmentResponse)
def track_shipment(shipment_id: int, db: Session = Depends(get_db)):
    """تتبع شحنة برقمها ومعرفة حالتها الحالية."""
    return LogisticService.track_shipment(db, shipment_id)


@router.patch("/{shipment_id}/status", response_model=ShipmentResponse)
def update_shipment_status(shipment_id: int, update: ShipmentStatusUpdate,
                           db: Session = Depends(get_db)):
    """تحديث حالة الشحنة ضمن مسار العمل المسموح."""
    return LogisticService.update_status(db, shipment_id, update.status)
