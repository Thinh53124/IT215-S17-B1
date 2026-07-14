from sqlalchemy.orm import Session
from fastapi import HTTPException
from .models import *
from .schemas import *


def get_package_detail(package_id:int,db:Session):
    package=db.query(Package).filter(Package.id==package_id).first()

    if package is None:
        raise HTTPException(status_code=404,detail="Package not found")

    return PackageResponse(
        id=package.id,
        package_code=package.package_code,
        weight=package.weight,
        warehouse=package.warehouse,
        waybill=package.waybill,
        trucks=package.trucks
    )


def create_package(package:PackageCreate,db:Session):
    warehouse=db.query(Warehouse).filter(Warehouse.id==package.warehouse_id).first()

    if warehouse is None:
        raise HTTPException(status_code=404,detail="Warehouse not found")

    existed=db.query(Package).filter(Package.package_code==package.package_code).first()

    if existed is not None:
        raise HTTPException(status_code=400,detail="Package code already exists")

    new_package=Package(package_code=package.package_code,weight=package.weight,warehouse_id=package.warehouse_id)

    db.add(new_package)
    db.commit()
    db.refresh(new_package)

    return new_package