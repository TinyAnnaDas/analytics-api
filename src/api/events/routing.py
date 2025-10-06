from fastapi import APIRouter
from .schemas import EventSchema
router = APIRouter()

# /api/events/
@router.get("/")
def read_events():
    # A bunch of items in a table
    return {
        "results": [1,2,3]
    }

@router.get("/{event_id}")
def get_events(event_id:int) -> EventSchema:
    # The :int is how we declare in the incoming datatype while
    # -> EventSchema the outgoing datatype.
    # A Single Row
    return {
        "id": event_id
    }