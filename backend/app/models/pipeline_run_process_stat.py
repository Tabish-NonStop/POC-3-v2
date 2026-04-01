from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class PipelineRunProcessStat(Base):
    __tablename__ = "pipeline_run_process_stats"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_run_id = Column(Integer, ForeignKey("pipeline_runs.id", ondelete="CASCADE"), nullable=False, index=True)

    run_id = Column(String, nullable=False, index=True)
    process_index = Column(Integer, nullable=True)
    process_name = Column(String, nullable=False, index=True)
    task_name = Column(String, nullable=True)
    process_hash = Column(String, nullable=True)

    pending_count = Column(Integer, nullable=True, default=0)
    submitted_count = Column(Integer, nullable=True, default=0)
    running_count = Column(Integer, nullable=True, default=0)
    succeeded_count = Column(Integer, nullable=True, default=0)
    cached_count = Column(Integer, nullable=True, default=0)
    failed_count = Column(Integer, nullable=True, default=0)
    aborted_count = Column(Integer, nullable=True, default=0)
    ignored_count = Column(Integer, nullable=True, default=0)
    retries_count = Column(Integer, nullable=True, default=0)
    completed_count = Column(Integer, nullable=True, default=0)
    total_count = Column(Integer, nullable=True, default=0)

    terminated = Column(Boolean, nullable=True)
    errored = Column(Boolean, nullable=True)

    peak_running = Column(Integer, nullable=True)
    peak_cpus = Column(Integer, nullable=True)
    peak_memory_bytes = Column(Integer, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    pipeline_run = relationship("PipelineRun", back_populates="process_stats")

    __table_args__ = (
        UniqueConstraint("run_id", "process_name", name="uq_run_process_stat"),
    )