from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.core.database import Base


class PipelineRunEvent(Base):
    __tablename__ = "pipeline_run_events"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_run_id = Column(Integer, ForeignKey("pipeline_runs.id", ondelete="CASCADE"), nullable=False, index=True)

    run_id = Column(String, nullable=False, index=True)
    run_name = Column(String, nullable=True, index=True)
    event_type = Column(String, nullable=True, index=True)
    utc_time = Column(String, nullable=True)

    payload = Column(JSONB, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    pipeline_run = relationship("PipelineRun", back_populates="events")