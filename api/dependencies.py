from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from models.database import get_database
from repository.book_repository import BookRepository
from services.book_service import BookService


def get_book_repository(db: AsyncIOMotorDatabase = Depends(get_database)) -> BookRepository:
    return BookRepository(db)


def get_book_service(repository: BookRepository = Depends(get_book_repository)) -> BookService:
    return BookService(repository)
