from fastapi import FastAPI, Depends, HTTPException, WebSocket, WebSocketDisconnect, BackgroundTasks
from fastapi.staticfiles import StaticFiles

from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid

from db import engine, Base, get_db
from models import Job
from schemas import JobCreate, JobResponse
from websocket_manager import manager
from job_runner import run_job

app = FastAPI(title="Browser Automation Job Runner")
app.mount("/static", StaticFiles(directory="."), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/jobs", response_model=JobResponse, status_code=202)
async def create_job(
    payload: JobCreate,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
):
    job = Job(
        id=str(uuid.uuid4()),
        url=str(payload.url),
        goal=payload.goal,
        status="pending",
    )

    db.add(job)
    await db.commit()
    await db.refresh(job)

    background_tasks.add_task(run_job, job.id, job.url, job.goal, db)

    return job


@app.get("/jobs/{job_id}", response_model=JobResponse)
async def get_job(job_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Job).where(Job.id == job_id))
    job = result.scalar_one_or_none()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


@app.websocket("/ws/{job_id}")
async def websocket_endpoint(job_id: str, websocket: WebSocket):
    await manager.connect(job_id, websocket)

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        manager.disconnect(job_id, websocket)


@app.get("/health")
async def health():
    return {"status": "ok"}