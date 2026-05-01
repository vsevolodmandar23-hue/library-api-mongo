from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, status

from api.dependencies import get_book_service
from schemas.book import BookCreate, BookRead, BooksPage, BookStatus
from services.book_service import BookService

router = APIRouter(prefix="/books", tags=["books"])


@router.get("", response_model=BooksPage, status_code=status.HTTP_200_OK)
async def get_books(
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    status_filter: BookStatus | None = Query(default=None, alias="status"),
    author: str | None = Query(default=None, min_length=1),
    sort_by: Literal["title", "year"] | None = None,
    sort_order: Literal["asc", "desc"] = "asc",
    service: BookService = Depends(get_book_service),
):
    items, total = await service.get_books(
        limit=limit,
        offset=offset,
        status=status_filter.value if status_filter else None,
        author=author,
        sort_by=sort_by,
        sort_order=sort_order,
    )
    return {"items": items, "limit": limit, "offset": offset, "total": total}


@router.get("/{book_id}", response_model=BookRead, status_code=status.HTTP_200_OK)
async def get_book(book_id: str, service: BookService = Depends(get_book_service)):
    book = await service.get_book(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book


@router.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, service: BookService = Depends(get_book_service)):
    return await service.create_book(book)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: str, service: BookService = Depends(get_book_service)):
    await service.delete_book(book_id)
    return None
