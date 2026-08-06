from sqlalchemy import (Column,Integer,String,DateTime,ForeignKey,Boolean,JSON)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.db.database import Base

class story(Base):
    __tablename__="story_jobs"

    id=Column(Integer,primary_key=True,index=True)
    jobs_id=Column(String,index=True,unique=True)
    session_id=Column(String,index=True)
    Theme=Column(String)
    status=Column(String)
    story_id=Column(Integer)
    error=Column(String)
    create_at=Column(DateTime(timezone=True),server_default=func.now())
    completed_job=Column(DateTime(timezone=True),nullable=True)

class storyNodes(Base):
    __tablename__="story_jobs"
    __table_args__={"extend_existing": True}

    id=Column(Integer,primary_key=True,index=True)
    story_id=Column(Integer,ForeignKey("stories.id"),index=True)
    content=Column(String)
    is_root=Column(Boolean,default=False)
    is_ending=Column(Boolean,default=False)
    is_winning_ending=Column(Boolean,default=False)
    options=Column(JSON,default=list)

    story=relationship(argument="Story")
