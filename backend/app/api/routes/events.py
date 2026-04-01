from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.nextflow_event import NextflowEvent
from app.schemas.event import NextflowEventCreate, NextflowEventResponse

router = APIRouter()


@router.post(
    "/nextflow",
    response_model=NextflowEventResponse,
    status_code=201
)
def ingest_nextflow_event(
    payload: NextflowEventCreate,
    db: Session = Depends(get_db)
):
    payload_dict = payload.model_dump()

    event_row = NextflowEvent(
        run_id=payload_dict.get("runId"),
        run_name=payload_dict.get("runName"),
        event_type=payload_dict.get("event"),
        utc_time=payload_dict.get("utcTime"),
        payload=payload_dict
    )

    db.add(event_row)
    db.commit()
    db.refresh(event_row)

    return event_row


@router.get(
    "/nextflow",
    response_model=List[NextflowEventResponse]
)
def list_nextflow_events(db: Session = Depends(get_db)):
    events = (
        db.query(NextflowEvent)
        .order_by(NextflowEvent.id.desc())
        .all()
    )
    return events


@router.get(
    "/nextflow/{event_id}",
    response_model=NextflowEventResponse
)
def get_nextflow_event(event_id: int, db: Session = Depends(get_db)):
    event = (
        db.query(NextflowEvent)
        .filter(NextflowEvent.id == event_id)
        .first()
    )

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event