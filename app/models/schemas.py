from pydantic import BaseModel

class StudentInput(BaseModel):
    strand: str
    grade: int
    interests: list[str] | None = None
