from pydantic import BaseModel, ConfigDict, Field
from datetime import date
class Query(BaseModel):
    model_config = ConfigDict(extra='forbid', allow_inf_nan=False)
    parameter: str = Field(pattern=r'^[A-Z][A-Z0-9_]{0,63}$')
    start: date | None = None
    end: date | None = None
    south: float = -90
    north: float = 90
    west: float = -180
    east: float = 180
    min_pressure: float = 0
    max_pressure: float = 12000
    limit: int = Field(1000, ge=1, le=10000)
