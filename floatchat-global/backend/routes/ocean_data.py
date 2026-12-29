from fastapi import APIRouter
from backend.models.query import Query
from backend.services.data_service import query
router=APIRouter()
@router.post("/ocean-data")
def endpoint(q: Query):
    return query(q)
