import secrets
from fastapi import Header, HTTPException
from backend.config import API_KEY

def authorize(x_api_key: str | None = Header(None)):
    if API_KEY and not secrets.compare_digest((x_api_key or '').encode(),API_KEY.encode()):
        raise HTTPException(401,'Invalid API key')
