from fastapi import APIRouter
router=APIRouter()
@router.get('/health')
def endpoint(): return {'status':'ok','scope':'API liveness only'}
