from collections import OrderedDict
from time import monotonic
from threading import Lock
from starlette.responses import JSONResponse
from backend.config import RATE_LIMIT
class RateLimiter:
    def __init__(self,app):
        self.app=app; self.clients=OrderedDict(); self.lock=Lock()
    async def __call__(self,scope,receive,send):
        if scope['type']=='http' and scope['method']!='OPTIONS':
            key=(scope.get('client') or ('unknown',))[0]; now=monotonic()
            with self.lock:
                start,count=self.clients.get(key,(now,0))
                if now-start>=60: start,count=now,0
                self.clients[key]=(start,count+1); self.clients.move_to_end(key)
                while len(self.clients)>10000: self.clients.popitem(last=False)
            if count>=RATE_LIMIT:
                return await JSONResponse({'detail':'Rate limit exceeded'},429,headers={'Retry-After':'60'})(scope,receive,send)
        await self.app(scope,receive,send)
