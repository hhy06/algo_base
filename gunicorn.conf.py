import multiprocessing
import os

# Server socket
bind = os.getenv("GUNICORN_BIND", "0.0.0.0:5000")

# Worker processes
workers = int(os.getenv("GUNICORN_WORKERS", multiprocessing.cpu_count() * 2 + 1))
worker_class = "sync"
timeout = int(os.getenv("ALGORITHM_TIMEOUT", 30))

# Logging
accesslog = os.getenv("LOG_FILE", "logs/app.log")
errorlog = os.getenv("LOG_FILE", "logs/app.log")
loglevel = os.getenv("LOG_LEVEL", "info")

# Process naming
proc_name = "algo_service"
