from sched import Event
from fastapi import APIRouter, Depends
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


@router.get("/{event_id}")
def get_event(event_id:int) -> EventModel:
    # The :int is how we declare in the incoming datatype while
    # -> EventSchema the outgoing datatype.
    # A Single Row
    return {
        "id": event_id
    }

# Update this data
# PUT /api/events/12
@router.put("/{event_id}")
def update_event(event_id:int, payload:EventUpdateSchema) -> EventModel:
    data = payload.model_dump() # p
    # a single row
    return {"id": event_id, **data}


# Delete this data
# DELETE /api/events/12
@router.delete("/{event_id}")
def delete_event(event_id:int) -> EventModel:
    # a single row
    return {"id": event_id}