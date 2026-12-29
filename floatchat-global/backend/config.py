import os
from pathlib import Path
DATA_ROOT = Path(os.getenv('ARGO_DATA_ROOT','./floatchat-data')).resolve()
API_KEY = os.getenv('FLOATCHAT_API_KEY','')
ORIGINS = os.getenv('FLOATCHAT_CORS_ORIGINS','http://localhost:5173').split(',')
RATE_LIMIT = 60
