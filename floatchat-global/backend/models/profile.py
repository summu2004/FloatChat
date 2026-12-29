from pydantic import BaseModel
class ProfileResult(BaseModel):
    profile_count: int
    possibly_truncated: bool
