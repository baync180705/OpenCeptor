import logging
import json
import sys

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    stream=sys.stdout
)
logger = logging.getLogger("RequestInspector")

def pretty_log_request(request_id: str, method: str, path: str, client_ip: str, 
                      url: str, headers: dict, query_params: dict, 
                      body_content: any, content_type: str):
    """
    Constructs the visual log block exactly like your Flask app.
    """
    separator = "=" * 80
    log_buffer = [f"\n{separator}"]
    log_buffer.append(f"🔥 Incoming Request | ID: {request_id}")
    log_buffer.append(separator)
    
    log_buffer.append(f"Method         : {method}")
    log_buffer.append(f"Path           : {path}")
    log_buffer.append(f"Client IP      : {client_ip}")
    log_buffer.append(f"Full URL       : {url}")
    
    if query_params:
        log_buffer.append(f"\n🔹 Query Params:")
        log_buffer.append(json.dumps(query_params, indent=2))
    
    log_buffer.append(f"\n🔹 Headers:")
    for k, v in headers.items():
        log_buffer.append(f"  {k}: {v}")
    
    log_buffer.append(f"\n🔹 Body:")
    if content_type == 'application/json':
        try:
            if isinstance(body_content, (dict, list)):
                log_buffer.append(json.dumps(body_content, indent=2))
            else:
                log_buffer.append(str(body_content))
        except Exception:
            log_buffer.append("  (Invalid JSON)")
    elif body_content:
        if isinstance(body_content, dict):
             log_buffer.append(json.dumps(body_content, indent=2))
        else:
             log_buffer.append(f"  {str(body_content)}")
    else:
        log_buffer.append("  <EMPTY>")

    log_buffer.append(separator + "\n")
    
    logger.info("\n".join(log_buffer))