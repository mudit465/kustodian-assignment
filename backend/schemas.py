from datetime import datetime
from typing import Optional
from pydantic import BaseModel, HttpUrl


class JobCreate(BaseModel):
    url: HttpUrl
    goal: str


class JobResponse(BaseModel):
    id: str
    url: str
    goal: str
    status: str
    logs: Optional[str]
    result: Optional[str]
    error: Optional[str]
    screenshot: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class WSEvent(BaseModel):
    type: str
    job_id: str
    message: str
    data: Optional[str] = None