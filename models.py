from pydantic import BaseModel

class MovieCreate(BaseModel):
    title: str
    description: str
    year: int

class MovieUpdate(BaseModel):
    title: str
    description: str
    year: int
