from fastapi import APIRouter
from backend.models.query import Query
from backend.services.data_service import analytics
router=APIRouter()
@router.post("/analytics")
def endpoint(q: Query):
    return analytics(q)
