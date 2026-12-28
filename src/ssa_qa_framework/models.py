from pydantic import BaseModel, Field


class Item(BaseModel):
    id: int = Field(ge=1)
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(ge=0, le=1000)


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(ge=0, le=1000)
