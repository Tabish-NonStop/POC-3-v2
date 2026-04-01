from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.pipeline import Pipeline
from app.models.pipeline_run import PipelineRun
from app.models.pipeline_run_artifact import PipelineRunArtifact
from app.models.pipeline_run_event import PipelineRunEvent
from app.models.pipeline_run_process_stat import PipelineRunProcessStat
from app.models.pipeline_task import PipelineTask
from app.schemas.dashboard import (
    PipelineResponse,
    PipelineRunArtifactResponse,
    PipelineRunEventResponse,
    PipelineRunProcessStatResponse,
    PipelineRunResponse,
    PipelineTaskResponse,
)

router = APIRouter()


@router.get("/pipelines", response_model=List[PipelineResponse])
def list_pipelines(db: Session = Depends(get_db)):
    return db.query(Pipeline).order_by(Pipeline.id.desc()).all()


@router.get("/runs", response_model=List[PipelineRunResponse])
def list_runs(db: Session = Depends(get_db)):
    return db.query(PipelineRun).order_by(PipelineRun.updated_at.desc()).all()


@router.get("/runs/active", response_model=List[PipelineRunResponse])
def list_active_runs(db: Session = Depends(get_db)):
    return (
        db.query(PipelineRun)
        .filter(PipelineRun.status.in_(["STARTING", "RUNNING"]))
        .order_by(PipelineRun.updated_at.desc())
        .all()
    )


@router.get("/runs/{run_id}", response_model=PipelineRunResponse)
def get_run(run_id: str, db: Session = Depends(get_db)):
    row = db.query(PipelineRun).filter(PipelineRun.run_id == run_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Run not found")
    return row


@router.get("/runs/{run_id}/events", response_model=List[PipelineRunEventResponse])
def get_run_events(run_id: str, db: Session = Depends(get_db)):
    return (
        db.query(PipelineRunEvent)
        .filter(PipelineRunEvent.run_id == run_id)
        .order_by(PipelineRunEvent.id.desc())
        .all()
    )


@router.get("/runs/{run_id}/tasks", response_model=List[PipelineTaskResponse])
def get_run_tasks(run_id: str, db: Session = Depends(get_db)):
    return (
        db.query(PipelineTask)
        .filter(PipelineTask.run_id == run_id)
        .order_by(PipelineTask.task_id.asc())
        .all()
    )


@router.get("/runs/{run_id}/process-stats", response_model=List[PipelineRunProcessStatResponse])
def get_run_process_stats(run_id: str, db: Session = Depends(get_db)):
    return (
        db.query(PipelineRunProcessStat)
        .filter(PipelineRunProcessStat.run_id == run_id)
        .order_by(PipelineRunProcessStat.process_name.asc())
        .all()
    )


@router.get("/runs/{run_id}/artifacts", response_model=List[PipelineRunArtifactResponse])
def get_run_artifacts(run_id: str, db: Session = Depends(get_db)):
    return (
        db.query(PipelineRunArtifact)
        .filter(PipelineRunArtifact.run_id == run_id)
        .order_by(PipelineRunArtifact.id.desc())
        .all()
    )