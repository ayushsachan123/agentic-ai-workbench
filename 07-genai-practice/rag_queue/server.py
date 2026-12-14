from fastapi import FastAPI, Query
from client.rq_client import queue
from queues.worker import process_query

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/chat")
def chat(
    query: str = Query(..., description="The query to process")
):
    job = queue.enqueue(process_query, query)
    return {"status": "Job enqueued", "job_id": job.id}

@app.get("/result")
def get_job_result(job_id: str=Query(..., description="The ID of the job to check")):
    job = queue.fetch_job(job_id)
    if job is None:
        return {"status": "Job not found"}
    elif job.is_finished:
        return {"status": "Job finished", "result": job.result}
    elif job.is_failed:
        return {"status": "Job failed", "error": str(job.exc_info)}
    else:
        return {"status": "Job in progress"}