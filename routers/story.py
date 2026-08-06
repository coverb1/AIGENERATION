from datetime import datetime
import uuid
from typing import Optional

from fastapi import (
    APIRouter,
    Depends,
    Cookie,
    Response,
    BackgroundTasks,
    HTTPException,
)

from sqlalchemy.orm import Session

from backend.db.database import get_db, SessionLocal
from backend.models.job import story
from backend.models.story import Story

from backend.schemas.story import (
    CreateStoryRequest,
    completeStoryNodeResponce,
    completeStoryResponse,
)

from backend.schemas.job import storyJobsresponse


router = APIRouter(
    prefix="/stories",
    tags=["stories"],
)


def get_session_id(session_id: Optional[str] = Cookie(None)):
    if not session_id:
        session_id = str(uuid.uuid4())

    return session_id


@router.post("/create", response_model=storyJobsresponse)
def create_story(
    request: CreateStoryRequest,
    background_tasks: BackgroundTasks,
    response: Response,
    session_id: str = Depends(get_session_id),
    db: Session = Depends(get_db),
):

    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
    )

    job_id = str(uuid.uuid4())

    job = story(
        jobs_id=job_id,
        session_id=session_id,
        Theme=request.theme,
        status="pending",
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


def generate_story_task(job_id: str, theme: str, session_id: str):

    db = SessionLocal()

    try:

        job = db.query(story).filter(
            story.jobs_id == job_id
        ).first()

        if not job:
            return

        try:
            job.status = "processing"
            db.commit()


            # Story generation logic will go here


            job.story_id = 1
            job.status = "completed"
            job.completed_job = datetime.now()

            db.commit()


        except Exception as e:

            job.status = "failed"
            job.error = str(e)

            db.commit()

    finally:
        db.close()


@router.get("/{story_id}/complete", response_model=completeStoryResponse)
def get_complete_story(
    story_id: int,
    db: Session = Depends(get_db)
):

    story = db.query(Story).filter(
        Story.id == story_id
    ).first()


    if not story:
        raise HTTPException(
            status_code=404,
            detail="Story not found"
        )


    complete_story = build_complete_story_tree(
        db,
        story
    )

    return complete_story



def build_complete_story_tree(
    db: Session,
    story: Story
) -> completeStoryResponse:

    # This function will build the full story tree
    # from StoryNode records.

    pass