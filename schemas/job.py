from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class storyJobBase(BaseModel):
    theme: str


class storyJobsresponse(BaseModel):
    jobs_id: str
    status: str
    create_at: datetime
    story_id: Optional[int] = None
    completed_job: Optional[datetime] = None
    error: Optional[str] = None

    class Config:
        from_attributes = True