import json
from fastapi import APIRouter
from backend.config import DATA_ROOT
router=APIRouter()
@router.get('/sync-status')
def endpoint():
    path=DATA_ROOT/'state'/'sync_status.json'
    if not path.exists(): return {'status':'unknown'}
    data=json.loads(path.read_text())
    return {k:v for k,v in data.items() if k in {'status','started_at','completed_at','last_successful_sync','duration_seconds','changes'}}
