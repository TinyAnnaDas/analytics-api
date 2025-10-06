from fastapi import APIRouter
from .schemas import EventListSchema, EventSchema
router = APIRouter()

# /api/events/
@router.get("/")
def read_events() -> EventListSchema:
    # A bunch of items in a table
    return {
        "results": [
            {"id": 1}, {"id":2}, {"id":3}
            ],
        "count": 3
    }

@router.get("/{event_id}")
def get_events(event_id:int) -> EventSchema:
    # The :int is how we declare in the incoming datatype while
    # -> EventSchema the outgoing datatype.
    # A Single Row
    return {
        "id": event_id
    }