from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from .database import *
from .models import *
from .schemas import *
from .service import *


Base.metadata.create_all(bind=engine)

app=FastAPI()


@app.on_event("startup")
def seed_data():
    db=next(get_db())

    if db.query(Warehouse).count()==0:
        w1=Warehouse(id=1,warehouse_name="Warehouse A",location="Hanoi")
        w2=Warehouse(id=2,warehouse_name="Warehouse B",location="Da Nang")
        db.add(w1)
        db.add(w2)
        db.commit()

    if db.query(Package).count()==0:
        p1=Package(id=1,package_code="PK001",weight=10.5,warehouse_id=1)
        p2=Package(id=2,package_code="PK002",weight=20.5,warehouse_id=2)
        db.add(p1)
        db.add(p2)
        db.commit()

    if db.query(Waybill).count()==0:
        w=Waybill(id=1,tracking_number="TR001",shipping_status="DELIVERING",package_id=1)
        db.add(w)
        db.commit()

    if db.query(Truck).count()==0:
        t1=Truck(id=1,license_plate="29A-12345")
        t2=Truck(id=2,license_plate="30B-67890")
        db.add(t1)
        db.add(t2)
        db.commit()

    db.close()


@app.get("/packages/{package_id}",response_model=PackageResponse)
def get_package(package_id:int,db:Session=Depends(get_db)):
    return get_package_detail(package_id,db)


@app.post("/packages",response_model=PackageResponse)
def add_package(package:PackageCreate,db:Session=Depends(get_db)):
    return create_package(package,db)