print("THIS IS MY MAIN.PY")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.db.database import create_tables
from backend.routers import job, story
from backend.core.config import settings


# Create database tables
create_tables()


# Create FastAPI app
app = FastAPI(
    title="Choose Your Own Adventure GAME API",
    description="API to generate cool story",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers

print("JOB FILE:", job.__file__)

app.include_router(job.router)

print("JOB.PY WAS LOADED")
print("JOB ROUTES:", job.router.routes)

app.include_router(story.router)


# Home route
@app.get("/")
def root():
    return {
        "message": "Choose Your Own Adventure GAME API is running!"
    }


# Print routes
print("========== ROUTES ==========")

for route in app.routes:
    if hasattr(route, "path"):
        print(
            route.path,
            getattr(route, "methods", "")
        )

print("============================")


# Start server
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )