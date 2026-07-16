from typing import Optional
from pydantic import BaseModel, ConfigDict

class PackageBase(BaseModel):
    package_code: str
    weight: float
    warehouse_id: int

class PackageUpdate(BaseModel):
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None

class PackageResponse(PackageBase):
    id: int
    model_config = ConfigDict(from_attributes=True)