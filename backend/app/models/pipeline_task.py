from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class PipelineTask(Base):
    __tablename__ = "pipeline_tasks"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_run_id = Column(Integer, ForeignKey("pipeline_runs.id", ondelete="CASCADE"), nullable=False, index=True)

    run_id = Column(String, nullable=False, index=True)
    task_id = Column(Integer, nullable=False, index=True)

    task_hash = Column(String, nullable=True, index=True)
    process_name = Column(String, nullable=True, index=True)
    task_name = Column(String, nullable=True, index=True)
    tag = Column(String, nullable=True)

    status = Column(String, nullable=True, index=True)
    attempt = Column(Integer, nullable=True)
    exit_code = Column(Integer, nullable=True)

    container = Column(String, nullable=True)
    workdir = Column(Text, nullable=True)

    cpus = Column(Integer, nullable=True)
    memory_bytes = Column(Integer, nullable=True)
    disk_bytes = Column(Integer, nullable=True)
    time_ms = Column(Integer, nullable=True)

    submit_ts = Column(String, nullable=True)
    start_ts = Column(String, nullable=True)
    complete_ts = Column(String, nullable=True)

    script = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    pipeline_run = relationship("PipelineRun", back_populates="tasks")

    __table_args__ = (
        UniqueConstraint("run_id", "task_id", name="uq_pipeline_task_run_task"),
    )