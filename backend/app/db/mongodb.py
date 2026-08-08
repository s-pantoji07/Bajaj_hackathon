from pymongo import MongoClient
from pymongo.errors import PyMongoError

from app.core.config import settings


class MongoDB:
    client: MongoClient | None = None
    database = None


mongodb = MongoDB()


def connect_to_mongodb() -> None:
    if not settings.MONGODB_URI:
        raise ValueError("MONGODB_URI is not configured")

    mongodb.client = MongoClient(
        settings.MONGODB_URI,
        serverSelectionTimeoutMS=5000,
    )

    mongodb.client.admin.command("ping")

    mongodb.database = mongodb.client[
        settings.MONGODB_DATABASE
    ]

    print("MongoDB connection established")


def close_mongodb_connection() -> None:
    if mongodb.client:
        mongodb.client.close()
        mongodb.client = None
        mongodb.database = None

        print("MongoDB connection closed")