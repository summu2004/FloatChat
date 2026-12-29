from fastapi import APIRouter
from backend.models.query import Query
from backend.services.data_service import profiles
router=APIRouter()
@router.post("/profiles")
def endpoint(q: Query):
    return profiles(q)
