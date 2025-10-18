import multiprocessing
import os

bind = "0.0.0.0:80"
workers = int(os.getenv("GUNICORN_WORKERS", max(2, multiprocessing.cpu_count() * 2 + 1)))
worker_class = os.getenv("GUNICORN_WORKER_CLASS", "gthread")
threads = int(os.getenv("GUNICORN_THREADS", 2))
timeout = int(os.getenv("GUNICORN_TIMEOUT", 30))

accesslog = "-"
errorlog = "-"
loglevel = "info"

keepalive = 75
