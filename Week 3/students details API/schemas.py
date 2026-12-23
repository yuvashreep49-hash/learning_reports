from pydantic import BaseModel, Field, ConfigDict


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(ge=17, le=100)
    department: str = Field(min_length=2, max_length=100)


class StudentResponse(StudentCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
