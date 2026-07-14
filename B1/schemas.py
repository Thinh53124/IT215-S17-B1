from pydantic import BaseModel


class WarehouseCreate(BaseModel):
    id:int
    warehouse_name:str
    location:str

    class Config:
        from_attributes=True


class WaybillResponse(BaseModel):
    id:int
    tracking_number:str
    shipping_status:str

    class Config:
        from_attributes=True


class TruckResponse(BaseModel):
    id:int
    license_plate:str

    class Config:
        from_attributes=True


class PackageCreate(BaseModel):
    package_code:str
    weight:float
    warehouse_id:int


class PackageResponse(BaseModel):
    id:int
    package_code:str
    weight:float
    warehouse:WarehouseCreate
    waybill:WaybillResponse | None
    trucks:list[TruckResponse]

    class Config:
        from_attributes=True