from pydantic import BaseModel
# The the design that might go into the database modal or comeout from a database modal is called a Schema.
class EventSchema(BaseModel):
    id: int
