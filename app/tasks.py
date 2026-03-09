import time
import logging
from .worker import celery_app

logger = logging.getLogger(__name__)

@celery_app.task(bind=True, name="process_heavy_document")
def heavy_processing_task(self, document_id: str, action: str):
    """
    Mock of a heavy IO-bound or CPU-bound process.
    e.g., Calling an LLM, generating RAG embeddings, validating heavy crypto signatures.
    """
    logger.info(f"[Worker] Received task for document {document_id} with action: {action}")
    
    # Simulate step 1: Parsing
    time.sleep(2)
    self.update_state(state='PROGRESS', meta={'step': 'Parsing Document', 'progress': 33})
    
    # Simulate step 2: Generating Vector Embeddings
    time.sleep(3)
    self.update_state(state='PROGRESS', meta={'step': 'Generating Embeddings', 'progress': 66})
    
    # Simulate step 3: Saving to DB
    time.sleep(1)
    
    logger.info(f"[Worker] Completed task for document {document_id}")
    return {"status": "success", "document_id": document_id, "result": "Extracted 450 tokens."}
