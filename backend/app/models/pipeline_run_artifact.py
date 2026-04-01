from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.core.database import Base


class PipelineRunArtifact(Base):
    __tablename__ = "pipeline_run_artifacts"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_run_id = Column(Integer, ForeignKey("pipeline_runs.id", ondelete="CASCADE"), nullable=False, index=True)

    run_id = Column(String, nullable=False, index=True)
    artifact_type = Column(String, nullable=False, index=True)
    file_name = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    content_type = Column(String, nullable=True)
    size_bytes = Column(Integer, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    pipeline_run = relationship("PipelineRun", back_populates="artifacts")

    __table_args__ = (
        UniqueConstraint("run_id", "artifact_type", "file_path", name="uq_run_artifact"),
    )