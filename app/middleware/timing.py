import time
import uuid
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

class RequestTimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        request_id = str(uuid.uuid4())
        
        request.state.request_id = request_id
        
        response = await call_next(request)
        
        duration = time.time() - start_time
        
        response.headers['X-Request-ID'] = request_id
        response.headers['X-Process-Time'] = f"{duration:.4f}s"
        
        return response