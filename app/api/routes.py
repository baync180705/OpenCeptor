from fastapi import APIRouter, HTTPException, Request, Query
from typing import Optional, Dict, Any
from datetime import datetime
from app.core.logger import pretty_log_request
from app.core.store import request_store

router = APIRouter()

@router.get("/_history")
async def get_request_history(
    after: Optional[datetime] = Query(None, description="Filter requests after this timestamp (ISO 8601)"),
    before: Optional[datetime] = Query(None, description="Filter requests before this timestamp (ISO 8601)")
):
    """
    Fetches logged requests from the global store.
    Usage: /_history?after=2024-01-01T10:00:00&before=2024-01-01T12:00:00
    """
    results = request_store.get_all(after=after, before=before)
    return {
        "count": len(results),
        "filters_applied": {"after": after, "before": before},
        "requests": results
    }


@router.api_route("/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
async def catch_all(request: Request, path: str):
    
    if path.startswith("_"):
        raise HTTPException(status_code=404)

    body_content = None
    content_type = request.headers.get("content-type", "")
    
    if "application/json" in content_type:
        try:
            body_content = await request.json()
        except:
            body_content = (await request.body()).decode()
    elif "form" in content_type:
        body_content = dict(await request.form())
    else:
        body_content = (await request.body()).decode()


    request_data = {
        "request_id": getattr(request.state, "request_id", None),
        "timestamp": datetime.now().isoformat(),
        "method": request.method,
        "path": f"/{path}",
        "client_ip": request.client.host if request.client else "Unknown",
        "url": str(request.url),
        "headers": dict(request.headers),
        "query_params": dict(request.query_params),
        "body_content": body_content,
        "content_type": content_type
    }

    request_store.add(request_data)

    pretty_log_request(
        request_id=request_data["request_id"],
        method=request_data["method"],
        path=request_data["path"],
        client_ip=request_data["client_ip"],
        url=request_data["url"],
        headers=request_data["headers"],
        query_params=request_data["query_params"],
        body_content=request_data["body_content"],
        content_type=request_data["content_type"]
    )

    if request_store.peek_response():
        response = request_store.fetch_and_pop_response()
        return {
            "status": "override",
            "response": response
        }
    
    return {
        "status": "received",
        "message": "Request logged successfully",
        "path": f"/{path}",
        "method": request.method,
        "request_id": request_data["request_id"],
        "echo": {
            "args": request_data["query_params"],
            "json": body_content if "application/json" in content_type else None,
            "form": body_content if "form" in content_type else None,
            "data": body_content if "json" not in content_type and "form" not in content_type else None
        }
    }

@router.post("/_response")
async def push_response(
    response: Dict[str, Any]
):
    """
    Push a response payload onto the response stack.
    """

    request_store.push_response(response_data=response)

    return {
        "status": "stored",
        "message": "Response pushed onto stack",
        "stack_size": request_store.response_count()
    }