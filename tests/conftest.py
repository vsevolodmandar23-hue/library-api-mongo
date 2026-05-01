import pytest
from httpx import ASGITransport, AsyncClient

from api.dependencies import get_book_service
from main import app
from schemas.book import BookCreate
from services.book_service import BookService


class FakeRepository:
    def __init__(self):
        self.books = []

    async def get_all(self, *, limit, offset, status=None, author=None, sort_by=None, sort_order="asc"):
        result = self.books
        if status:
            result = [book for book in result if book["status"] == status]
        if author:
            result = [book for book in result if author.lower() in book["author"].lower()]
        if sort_by:
            result = sorted(result, key=lambda book: book[sort_by], reverse=sort_order == "desc")
        total = len(result)
        return result[offset:offset + limit], total

    async def get_by_id(self, book_id):
        return next((book for book in self.books if book["_id"] == book_id), None)

    async def create(self, book: BookCreate):
        document = {"_id": f"book-{len(self.books) + 1}", **book.model_dump()}
        document["status"] = document["status"].value if hasattr(document["status"], "value") else document["status"]
        self.books.append(document)
        return document

    async def delete(self, book_id):
        self.books = [book for book in self.books if book["_id"] != book_id]


@pytest.fixture
async def client():
    fake_repository = FakeRepository()
    app.dependency_overrides[get_book_service] = lambda: BookService(fake_repository)
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as test_client:
        yield test_client
    app.dependency_overrides.clear()
