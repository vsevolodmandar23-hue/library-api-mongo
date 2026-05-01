from typing import Any
from uuid import uuid4

from motor.motor_asyncio import AsyncIOMotorDatabase

from schemas.book import BookCreate


class BookRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["books"]

    async def get_all(
        self,
        *,
        limit: int,
        offset: int,
        status: str | None = None,
        author: str | None = None,
        sort_by: str | None = None,
        sort_order: str = "asc",
    ) -> tuple[list[dict[str, Any]], int]:
        query: dict[str, Any] = {}
        if status:
            query["status"] = status
        if author:
            query["author"] = {"$regex": author, "$options": "i"}

        sort_map = {"title": "title", "year": "year"}
        sort_field = sort_map.get(sort_by or "")
        direction = -1 if sort_order == "desc" else 1

        cursor = self.collection.find(query)
        if sort_field:
            cursor = cursor.sort(sort_field, direction)

        total = await self.collection.count_documents(query)
        items = await cursor.skip(offset).limit(limit).to_list(length=limit)
        return items, total

    async def get_by_id(self, book_id: str) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": book_id})

    async def create(self, book: BookCreate) -> dict[str, Any]:
        document = {"_id": str(uuid4()), **book.model_dump()}
        document["status"] = document["status"].value if hasattr(document["status"], "value") else document["status"]
        await self.collection.insert_one(document)
        return document

    async def delete(self, book_id: str) -> None:
        await self.collection.delete_one({"_id": book_id})
