from fastapi import FastAPI
from database import engine, Base
from router.logistics_router import router as logistics_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Logistics Warehouse & Waybill System API")

app.include_router(logistics_router)