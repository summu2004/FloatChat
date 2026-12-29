import logging
from fastapi.responses import JSONResponse

def install(app):
    @app.exception_handler(ValueError)
    async def invalid(request,exc):
        return JSONResponse({'detail':'Invalid query or upstream response'},422)
    @app.exception_handler(Exception)
    async def failed(request,exc):
        logging.getLogger(__name__).error('Request failed',exc_info=exc)
        return JSONResponse({'detail':'Internal service error'},500)
