import uuid
from typing import Optional
from datetime import datetime
from fastapi import FastAPI,Depends,HTTPException,Cookie,Response,BackgroundTasks
from sqlalchemy.orm import Session

from backend.db.database import get_db,SessionLocal
from backend.models.story import Story ,StoryNode
from backend.models.job import str