import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel
from utils.startup import check_and_init, save_job
from orchestrator import orchestrate


@asynccontextmanager
async def lifespan(app: FastAPI):
    check_and_init()
    yield


app = FastAPI(title="ShopMind Cluster Agent", version="1.0.0", lifespan=lifespan)


class InvokeRequest(BaseModel):
    task: str
    context: dict = {}


@app.post("/invoke")
def invoke(req: InvokeRequest):
    job_id = str(uuid.uuid4())
    result = orchestrate(req.task, req.context)
    save_job(
        job_id=job_id,
        task=req.task,
        agents_called=result["agents_called"],
        result=result["result"],
        usage=result["usage"],
    )
    return {
        "job_id":        job_id,
        "result":        result["result"],
        "agents_called": result["agents_called"],
        "steps":         result["steps"],
        "usage":         result["usage"],
    }


@app.get("/health")
def health():
    return {"status": "ok", "service": "agent-cluster"}
