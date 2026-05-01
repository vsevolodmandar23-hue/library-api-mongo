from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from settings import settings

client = AsyncIOMotorClient(settings.mongo_url)


def get_database() -> AsyncIOMotorDatabase:
    return client[settings.mongo_db]
