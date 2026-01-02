import multiprocessing
from app.core.config import settings
import os

mode = os.getenv("MODE", "prod").lower()

bind = f"0.0.0.0:{settings.PORT}"
worker_class = "uvicorn.workers.UvicornWorker"

if mode == "debug":
    workers = 1
    reload = True
    loglevel = "debug"
    print("Gunicorn running in DEBUG mode (Reload active, 2 workers)")

else:
    cores = multiprocessing.cpu_count()
    workers = max(1, cores)
    
    reload = False
    loglevel = "info"
    print(f"Gunicorn running in PROD mode ({workers} workers)")

accesslog = "-"
errorlog = "-"