import os
from celery import Celery

# Redis is our Message Broker. The FastAPI app pushes messages here, and workers pull from here.
REDIS_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "flownode_worker",
    broker=REDIS_URL,
    backend=REDIS_URL, # We also use Redis to store the results of the tasks
    include=['app.tasks']
)

# Optional: Configuration optimizations for high-throughput
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600, # 1 hour max processing per task
)
