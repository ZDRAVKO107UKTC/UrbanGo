from pydantic import BaseModel, ConfigDict

class DriverAvailabilityUpdate(BaseModel):
    driver_available: bool

class DriverAvailabilityOut(BaseModel):
    id: int
    driver_available: bool

    model_config = ConfigDict(from_attributes=True)
