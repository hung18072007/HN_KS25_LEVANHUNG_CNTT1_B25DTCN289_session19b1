from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.warehouse_schema import WarehouseCreate, WarehouseResponse, WarehouseDetailResponse
from schemas.package_schema import PackageUpdate, PackageResponse
from services import logistics_service

router = APIRouter(prefix="/logistics", tags=["Logistics Management"])

@router.post(
    "/warehouses",
    response_model=WarehouseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse_endpoint(
    data: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return logistics_service.create_warehouse(db=db, data=data)

@router.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_warehouse_detail_endpoint(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return logistics_service.get_warehouse_detail(db=db, warehouse_id=warehouse_id)

@router.patch(
    "/packages/{package_id}",
    response_model=PackageResponse,
    status_code=status.HTTP_200_OK
)
def update_package_endpoint(
    package_id: int,
    data: PackageUpdate,
    db: Session = Depends(get_db)
):
    return logistics_service.update_package(db=db, package_id=package_id, data=data)

@router.delete(
    "/waybills/{waybill_id}",
    status_code=status.HTTP_200_OK
)
def delete_waybill_endpoint(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    return logistics_service.delete_waybill(db=db, waybill_id=waybill_id)