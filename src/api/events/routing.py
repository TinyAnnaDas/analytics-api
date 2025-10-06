from fastapi import APIRouter
from .schemas import EventListSchema, EventSchema, EventCreateSchema, EventUpdateSchema
router = APIRouter()

# GET DATA HERE
# List View
# GET /api/events/
@router.get("/")
def read_events() -> EventListSchema:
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
    print(payload.page)
    return {"id": 123}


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
    print(payload.description)
    # a single row
    return {"id": event_id}


# Delete this data
# DELETE /api/events/12
@router.delete("/{event_id}")
def delete_event(event_id:int) -> EventSchema:
    # a single row
    return {"id": event_id}