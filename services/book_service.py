from repository.book_repository import BookRepository
from schemas.book import BookCreate


class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    async def get_books(self, **kwargs):
        return await self.repository.get_all(**kwargs)

    async def get_book(self, book_id: str):
        return await self.repository.get_by_id(book_id)

    async def create_book(self, book: BookCreate):
        return await self.repository.create(book)

    async def delete_book(self, book_id: str) -> None:
        await self.repository.delete(book_id)
