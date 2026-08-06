from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from backend.db.database import Base


class story(Base):
    __tablename__ = "story_jobs"

    id = Column(Integer, primary_key=True, index=True)

    jobs_id = Column(String, index=True, unique=True)

    session_id = Column(String, index=True)

    Theme = Column(String)

    status = Column(String)

    story_id = Column(Integer)

    error = Column(String)

    create_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    completed_job = Column(
        DateTime(timezone=True),
        nullable=True
    )