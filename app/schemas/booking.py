from pydantic import BaseModel, ConfigDict, Field

class BookingCreate(BaseModel):
    rider_id: int = Field(..., gt=0)
    vehicle_id: int = Field(..., gt=0)

class BookingOut(BaseModel):
    id: int
    rider_id: int
    driver_id: int | None
    vehicle_id: int
    status: str

    model_config = ConfigDict(from_attributes=True)
