from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class BookStatus(str, Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"


class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=120)
    description: Optional[str] = Field(default=None, max_length=2000)
    status: BookStatus = BookStatus.AVAILABLE
    year: int = Field(..., ge=0, le=2100)


class BookCreate(BookBase):
    pass


class BookRead(BookBase):
    id: str = Field(..., alias="_id")

    model_config = ConfigDict(populate_by_name=True)


class BooksPage(BaseModel):
    items: list[BookRead]
    limit: int
    offset: int
    total: int
