from datetime import UTC, datetime
from enum import Enum
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


class ClipType(str, Enum):
    VIDEO = "video"
    IMAGE = "image"
    CAPTION = "caption"


class JobType(str, Enum):
    TRANSCRIBE = "transcribe"
    ANALYZE_STYLE = "analyze_style"
    COMPILE_CONTEXT = "compile_context"
    GENERATE_ASSET = "generate_asset"
    EXPORT = "export"


class JobStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETE = "complete"
    FAILED = "failed"


class Clip(BaseModel):
    id: str = Field(default_factory=lambda: f"clip_{uuid4().hex[:8]}")
    type: ClipType
    timeline_start: float = Field(ge=0)
    timeline_end: float = Field(gt=0)
    source_trim_start: float = Field(default=0, ge=0)
    source_trim_end: float = Field(default=0, ge=0)
    prompt_used: str | None = None
    asset_url: str | None = None


class Timeline(BaseModel):
    project_id: str
    aspect_ratio: Literal["9:16", "1:1", "16:9"] = "9:16"
    tracks: dict[str, list[Clip]] = Field(
        default_factory=lambda: {
            "primary_video": [],
            "b_roll": [],
            "captions": [],
        },
    )


class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    source_video_url: str | None = None
    creator_notes: str | None = None


class Project(BaseModel):
    id: str
    name: str
    source_video_url: str | None = None
    creator_notes: str | None = None
    created_at: datetime
    timeline: Timeline


class TimelinePatch(BaseModel):
    aspect_ratio: Literal["9:16", "1:1", "16:9"] | None = None
    tracks: dict[str, list[Clip]] | None = None


class JobCreate(BaseModel):
    project_id: str
    type: JobType
    clip_id: str | None = None
    prompt: str | None = None


class Job(BaseModel):
    id: str
    project_id: str
    type: JobType
    status: JobStatus
    progress: int = Field(ge=0, le=100)
    clip_id: str | None = None
    prompt: str | None = None
    created_at: datetime


app = FastAPI(
    title="Kuma AI API",
    version="0.1.0",
    description="Project, timeline, and generation job API for Kuma AI.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

projects: dict[str, Project] = {}
jobs: dict[str, Job] = {}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/projects", response_model=Project, status_code=201)
def create_project(payload: ProjectCreate) -> Project:
    project_id = f"proj_{uuid4().hex[:8]}"
    project = Project(
        id=project_id,
        name=payload.name,
        source_video_url=payload.source_video_url,
        creator_notes=payload.creator_notes,
        created_at=datetime.now(UTC),
        timeline=Timeline(project_id=project_id),
    )
    projects[project_id] = project
    return project


@app.get("/projects", response_model=list[Project])
def list_projects() -> list[Project]:
    return list(projects.values())


@app.get("/projects/{project_id}", response_model=Project)
def get_project(project_id: str) -> Project:
    project = projects.get(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@app.patch("/timelines/{project_id}", response_model=Timeline)
def patch_timeline(project_id: str, payload: TimelinePatch) -> Timeline:
    project = projects.get(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")

    update = payload.model_dump(exclude_unset=True)
    project.timeline = project.timeline.model_copy(update=update)
    projects[project_id] = project
    return project.timeline


@app.post("/jobs/generate", response_model=Job, status_code=202)
def create_generation_job(payload: JobCreate) -> Job:
    if payload.project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")

    job = Job(
        id=f"job_{uuid4().hex[:8]}",
        project_id=payload.project_id,
        type=payload.type,
        status=JobStatus.QUEUED,
        progress=0,
        clip_id=payload.clip_id,
        prompt=payload.prompt,
        created_at=datetime.now(UTC),
    )
    jobs[job.id] = job
    return job


@app.get("/jobs/{job_id}", response_model=Job)
def get_job(job_id: str) -> Job:
    job = jobs.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
