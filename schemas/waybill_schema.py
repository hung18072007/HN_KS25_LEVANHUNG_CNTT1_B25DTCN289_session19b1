from pydantic import BaseModel, ConfigDict

class WaybillCreate(BaseModel):
    tracking_number: str
    shipping_status: str
    package_id: int

class WaybillResponse(WaybillCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)