from fastapi import Depends
from .middleware.security import authorize
protected = [Depends(authorize)]
