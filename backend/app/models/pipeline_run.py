from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.core.database import Base


class PipelineRun(Base):
    __tablename__ = "pipeline_runs"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_id = Column(Integer, ForeignKey("pipelines.id", ondelete="CASCADE"), nullable=False, index=True)

    run_id = Column(String, nullable=False, unique=True, index=True)
    run_name = Column(String, nullable=True, index=True)

    status = Column(String, nullable=False, default="UNKNOWN", index=True)
    latest_event_type = Column(String, nullable=True, index=True)

    script_name = Column(String, nullable=True)
    script_file = Column(String, nullable=True)
    command_line = Column(Text, nullable=True)
    profile = Column(String, nullable=True)
    container_engine = Column(String, nullable=True)

    project_dir = Column(String, nullable=True)
    launch_dir = Column(String, nullable=True)
    output_dir = Column(String, nullable=True)
    work_dir = Column(String, nullable=True)
    user_name = Column(String, nullable=True)

    started_at = Column(String, nullable=True)
    completed_at = Column(String, nullable=True)
    duration_ms = Column(Integer, nullable=True)

    success = Column(Boolean, nullable=True)
    exit_status = Column(Integer, nullable=True)
    error_message = Column(Text, nullable=True)
    error_report = Column(Text, nullable=True)

    total_count = Column(Integer, nullable=True, default=0)
    succeeded_count = Column(Integer, nullable=True, default=0)
    failed_count = Column(Integer, nullable=True, default=0)
    running_count = Column(Integer, nullable=True, default=0)
    pending_count = Column(Integer, nullable=True, default=0)
    submitted_count = Column(Integer, nullable=True, default=0)
    cached_count = Column(Integer, nullable=True, default=0)
    progress_percent = Column(Float, nullable=True, default=0.0)

    parameters = Column(JSONB, nullable=True)
    workflow_metadata = Column(JSONB, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    pipeline = relationship("Pipeline", back_populates="runs")
    events = relationship("PipelineRunEvent", back_populates="pipeline_run", cascade="all, delete-orphan")
    tasks = relationship("PipelineTask", back_populates="pipeline_run", cascade="all, delete-orphan")
    process_stats = relationship("PipelineRunProcessStat", back_populates="pipeline_run", cascade="all, delete-orphan")
    artifacts = relationship("PipelineRunArtifact", back_populates="pipeline_run", cascade="all, delete-orphan")