from fastapi import APIRouter
from backend.models.query import Query
from backend.services.export_service import export
router=APIRouter()
@router.post('/exports')
def endpoint(q: Query): return export(q)
