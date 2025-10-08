from fastapi import APIRouter
from api.db.config import DATABASE_URL
from .schemas import (
    EventListSchema,
    EventSchema,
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
@router.post("/")
def create_events(payload:EventCreateSchema) -> EventSchema:
    data = payload.model_dump() # payload -> dictionary -> pydantic
    return {"id": 123, **data}


@router.get("/{event_id}")
def get_event(event_id:int) -> EventSchema:
    # The :int is how we declare in the incoming datatype while
    # -> EventSchema the outgoing datatype.
    # A Single Row
    return {
        "id": event_id
    }

# Update this data
# PUT /api/events/12
@router.put("/{event_id}")
def update_event(event_id:int, payload:EventUpdateSchema) -> EventSchema:
    data = payload.model_dump() # p
    # a single row
    return {"id": event_id, **data}


# Delete this data
# DELETE /api/events/12
@router.delete("/{event_id}")
def delete_event(event_id:int) -> EventSchema:
    # a single row
    return {"id": event_id}