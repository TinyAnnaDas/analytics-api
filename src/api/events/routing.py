from fastapi import APIRouter, Depends
from sqlmodel import Session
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
@router.get("/")
def read_events() -> EventListSchema:
    # import os
    # db_url = os.environ.get("DATABASE_URL")
    print(DATABASE_URL)
    # A bunch of items in a table
    return {
        "results": [
            {"id": 1}, {"id":2}, {"id":3}
            ],
        "count": 3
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