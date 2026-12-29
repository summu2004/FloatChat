from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import ORIGINS
from .dependencies import protected
from .middleware.rate_limiter import RateLimiter
from .middleware.error_handler import install
from .routes import chat,floats,profiles,ocean_data,analytics,visualization,exports,sync_status,health
app=FastAPI(title='FloatChat Global',version='0.1.0')
install(app)
app.add_middleware(RateLimiter)
app.add_middleware(CORSMiddleware,allow_origins=ORIGINS,allow_methods=['GET','POST'],allow_headers=['Content-Type','X-API-Key'],expose_headers=['X-Possibly-Truncated','Content-Disposition'])
for module in (chat,floats,profiles,ocean_data,analytics,visualization,exports,sync_status):
    app.include_router(module.router,prefix='/api/v1',dependencies=protected)
app.include_router(health.router,prefix='/api/v1')
