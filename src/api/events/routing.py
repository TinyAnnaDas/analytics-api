from sched import Event
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from api.db.session import get_session
from api.db.config import DATABASE_URL
from .models import (
    EventListSchema,
    EventModel,
    EventCreateSchema,
    EventUpdateSchema
)
router = APIRouter()

# GET DATA HERE
# List View
# GET /api/events/
@router.get("/", response_model=EventListSchema)
def read_events(session: Session = Depends(get_session)):
    query = select(EventModel).order_by(EventModel.id.asc()).limit(5)
    results = session.exec(query).all()
    # print(DATABASE_URL)
    # A bunch of items in a table
    return {
        "results": results,
        "count": len(results)
    }

# SEND DATA HERE
# Create View
# POST /api/events/
@router.post("/", response_model=EventModel)
def create_events(payload:EventCreateSchema,
                  session: Session = Depends(get_session)):
    data = payload.model_dump() # payload -> dictionary -> pydantic
    obj = EventModel.model_validate(data)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.get("/{event_id}", response_model=EventModel)
def get_event(event_id:int, session: Session = Depends(get_session)):
    query = select(EventModel).where(EventModel.id == event_id)
    result = session.exec(query).first()
    if not result:
        raise HTTPException(status_code=404, detail="Event not found")
    return result

# Update this data
# PUT /api/events/12
@router.put("/{event_id}", response_model=EventModel)
def update_event(event_id:int,
                 payload: EventUpdateSchema,
                 session: Session = Depends(get_session)):

    query = select(EventModel).where(EventModel.id == event_id)
    obj = session.exec(query).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Event not found")

    data = payload.model_dump()
    for k,v in data.items():
        setattr(obj,k,v)

    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


# Delete this data
# DELETE /api/events/12
@router.delete("/{event_id}", response_model=EventModel)
def delete_event(event_id:int,  session: Session = Depends(get_session)):
    query = select(EventModel).where(EventModel.id == event_id)
    obj = session.exec(query).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Event not found")

    deleted_obj = obj

    session.delete(obj)
    session.commit()
    return deleted_obj
