from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()


class Database:

    client = None
    db = None

    @classmethod
    def connect(cls):

        try:

            cls.client = MongoClient(
                os.getenv("MONGO_URI"),
                tls=True,
                serverSelectionTimeoutMS=5000
            )

            cls.client.admin.command("ping")

            cls.db = cls.client["workspace_db"]

            print("MongoDB Atlas Connected Successfully")

            return cls.db

        except Exception as e:

            print("MongoDB Connection Error:", e)

            return None