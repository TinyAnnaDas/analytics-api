# The the design that might go into the database modal or comeout from a database modal is called a Schema.
from typing import List, Optional
from pydantic import BaseModel, Field

"""
id
path
description
"""
class EventCreateSchema(BaseModel):
    page: str
    description: Optional[str] = Field(default="My Description")

class EventUpdateSchema(BaseModel):
    description: str
class EventSchema(BaseModel):
    id: int
    page: Optional[str] = ""
    description: Optional[str] = ""



class EventListSchema(BaseModel):
    results: List[EventSchema]
    count: int

