from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.db.database import create_tables
from backend.routers import job, story
from backend.core.config import settings

create_tables()


app = FastAPI(
    title="Choose Your Own Adventure GAME API",
    description="API to generate cool story",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Add routers to FastAPI
app.include_router(
    job.router,
    prefix=settings.API_PREFIX
)

app.include_router(
    story.router,
    prefix=settings.API_PREFIX
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )