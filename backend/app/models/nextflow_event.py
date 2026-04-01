from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.dialects.postgresql import JSONB

from app.models.base import Base


class NextflowEvent(Base):
    __tablename__ = "nextflow_events"

    id = Column(Integer, primary_key=True, index=True)

    run_id = Column(String, nullable=True, index=True)
    run_name = Column(String, nullable=True, index=True)
    event_type = Column(String, nullable=True, index=True)
    utc_time = Column(String, nullable=True)

    payload = Column(JSONB, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)