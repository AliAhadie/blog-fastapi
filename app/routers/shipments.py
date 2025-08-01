from fastapi import APIRouter
from schemas.shipments import ShipmentCreate
from dependencies.db import get_db
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi import status
from models.shipments import Shipment
from fastapi import HTTPException
from schemas.shipments import ShipmentUpdate

db_dependency=Annotated[Session,Depends(get_db)]

router=APIRouter(prefix="/shipments",tags=["shipments"]
)

@router.post('/',status_code=status.HTTP_201_CREATED)
def create_shipment(shipment:ShipmentCreate,db:db_dependency):
    try:
        shipment_data=Shipment(**shipment.model_dump())
        db.add(shipment_data)
        db.commit()
        db.refresh(shipment_data)
        return shipment_data
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e))

@router.put('/{shipment_id}',status_code=status.HTTP_200_OK)
def update_shipment(shipment_id:int,shipment:ShipmentUpdate,db:db_dependency):
    try:
        shipment_data=db.query(Shipment).filter(Shipment.id==shipment_id).first()
        if not shipment_data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Shipment not found")
        shipment_data.status=shipment.status
        db.commit()
        db.refresh(shipment_data)
        return shipment_data
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e))

