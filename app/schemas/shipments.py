from pydantic import BaseModel
from pydantic import Field
from models.shipments import ShipmentStatus

class ShipmentBase(BaseModel):
    content: str = Field(min_length=3,max_length=50)
    weight: float = Field(gt=0)
    destination: int = Field(gt=0)

class ShipmentCreate(ShipmentBase):
    pass
class ShipmentUpdate(BaseModel):
    status: ShipmentStatus = Field(default=ShipmentStatus.PENDING)