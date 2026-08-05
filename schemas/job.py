from typing import Optional
from datetime import datetime
from pydantic import BaseModel

class storyJobBase(BaseModel):
    theme:str

class storyJobsresponse(BaseModel):
    job_id:int
    status:str
    created_at:datetime
    story_id:Optional[int]=None
    complete_at:Optional[datetime]=None
    error:Optional[str]=None

    class Config:
        from_attribute=True