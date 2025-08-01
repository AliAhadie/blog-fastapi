from database import Base
from sqlalchemy import Column, Integer, String,DateTime,Float
from datetime import datetime,timedelta
from enum import Enum

class ShipmentStatus(str,Enum):
    PENDING = "pending"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    weight = Column(Float)
    destination = Column(Integer)
    status=Column(String,default=ShipmentStatus.PENDING)
    estimated_delivery_date=Column(DateTime,default=datetime.now()+timedelta(days=7))
    

