from typing import List
from pydantic import BaseModel, ConfigDict
from schemas.package_schema import PackageResponse

class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str

class WarehouseResponse(WarehouseCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class WarehouseDetailResponse(WarehouseResponse):
    packages: List[PackageResponse] = []
    model_config = ConfigDict(from_attributes=True)