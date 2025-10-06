# The the design that might go into the database modal or comeout from a database modal is called a Schema.
from typing import List
from pydantic import BaseModel
class EventSchema(BaseModel):
    id: int

class EventListSchema(BaseModel):
    results: List[EventSchema]
    count: int