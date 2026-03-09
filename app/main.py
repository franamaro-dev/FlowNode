from fastapi import FastAPI
from pydantic import BaseModel
from .tasks import heavy_processing_task

app = FastAPI(
    title="FlowNode Async Gateway",
    description="Microservice Gateway for dispatching heavy workloads to Celery."
)

class DocumentRequest(BaseModel):
    document_id: str
    action: str

@app.post("/api/v1/jobs/enqueue", status_code=202)
async def enqueue_job(request: DocumentRequest):
    """
    Enqueues a heavy job to the Celery worker and returns immediately.
    """
    # .delay() is the magic. It sends the message to the Redis Broker and returns instantly.
    task = heavy_processing_task.delay(request.document_id, request.action)
    
    return {
        "status": "Accepted",
        "task_id": task.id,
        "message": f"Job for document {request.document_id} is processing in the background."
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "FlowNode API Gateway"}
