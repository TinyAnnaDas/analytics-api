# The the design that might go into the database modal or comeout from a database modal is called a Schema.
# A spreadsheet has limits - to the number of rows it won't open hence database.
from typing import List, Optional
# from pydantic import BaseModel, Field
from sqlmodel import SQLModel, Field

"""
id
path
description

"""

class EventModel(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    # id: int
    page: Optional[str] = ""
    description: Optional[str] = ""


class EventCreateSchema(SQLModel):
    page: str
    description: Optional[str] = Field(default="My Description")

class EventUpdateSchema(SQLModel):
    description: str

class EventListSchema(SQLModel):
    results: List[EventModel]
    count: int

