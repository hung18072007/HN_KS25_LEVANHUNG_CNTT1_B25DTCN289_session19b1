from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from modules.warehouse import Warehouse
from modules.package import Package
from modules.waybill import Waybill
from schemas.warehouse_schema import WarehouseCreate
from schemas.package_schema import PackageUpdate

def create_warehouse(db: Session, data: WarehouseCreate):
    new_warehouse = Warehouse(**data.model_dump())
    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)
    return new_warehouse

def get_warehouse_detail(db: Session, warehouse_id: int):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nhà kho không tồn tại"
        )
    return warehouse

def update_package(db: Session, package_id: int, data: PackageUpdate):
    package = db.query(Package).filter(Package.id == package_id).first()
    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kiện hàng không tồn tại"
        )

    update_data = data.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không có dữ liệu cập nhật được truyền lên"
        )

    for key, value in update_data.items():
        setattr(package, key, value)

    db.commit()
    db.refresh(package)
    return package

def delete_waybill(db: Session, waybill_id: int):
    waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not waybill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vận đơn không tồn tại"
        )

    db.delete(waybill)
    db.commit()
    return {"message": f"Đã xóa vĩnh viễn Vận đơn có ID: {waybill_id} thành công."}
