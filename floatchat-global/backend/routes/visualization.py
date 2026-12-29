from typing import Literal
from fastapi import APIRouter
from backend.models.query import Query
from backend.services.visualization_service import visualize
router=APIRouter()
@router.post('/visualization')
def endpoint(q: Query, kind: Literal['scatter','profile','map']='scatter'): return visualize(q,kind)
