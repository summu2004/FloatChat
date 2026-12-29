from pydantic import BaseModel
class FloatResult(BaseModel):
    float_ids: list[str]
    possibly_truncated: bool
