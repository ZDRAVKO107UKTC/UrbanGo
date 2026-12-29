from pydantic import BaseModel, ConfigDict

class VehicleOut(BaseModel):
    id: int
    vehicle_type: str
    plate_number: str | None = None
    model: str | None = None
    status: str
    available: bool

    model_config = ConfigDict(from_attributes=True)
