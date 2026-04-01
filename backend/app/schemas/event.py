from typing import Any, Dict, Optional

from pydantic import BaseModel


class NextflowEventCreate(BaseModel):
    metadata: Optional[Dict[str, Any]] = None
    runId: Optional[str] = None
    event: Optional[str] = None
    runName: Optional[str] = None
    utcTime: Optional[str] = None


class NextflowEventResponse(BaseModel):
    id: int
    run_id: Optional[str] = None
    run_name: Optional[str] = None
    event_type: Optional[str] = None
    utc_time: Optional[str] = None
    payload: Dict[str, Any]

    class Config:
        from_attributes = True