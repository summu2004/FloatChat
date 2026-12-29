from fastapi import APIRouter
from backend.models.query import Query
from backend.services.data_service import floats
router=APIRouter()
@router.post("/floats")
def endpoint(q: Query):
    return floats(q)
