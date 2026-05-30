from config.database import Database
from models.user_model import User

import bcrypt
import jwt
import os

from dotenv import load_dotenv

load_dotenv()

db = Database.connect()

users_collection = db["users"]


class AuthService:

    @staticmethod
    def register(data):

        existing_user = users_collection.find_one({
            "email": data["email"]
        })

        if existing_user:

            return {
                "success": False,
                "message": "User already exists"
            }

        hashed_password = bcrypt.hashpw(
            data["password"].encode("utf-8"),
            bcrypt.gensalt()
        )

        user = User(
            data["name"],
            data["email"],
            hashed_password
        )

        users_collection.insert_one(
            user.to_dict()
        )

        return {
            "success": True,
            "message": "User Registered Successfully"
        }

    @staticmethod
    def login(data):

        user = users_collection.find_one({
            "email": data["email"]
        })

        if not user:

            return {
                "success": False,
                "message": "User not found"
            }

        password_check = bcrypt.checkpw(
            data["password"].encode("utf-8"),
            user["password"]
        )

        if not password_check:

            return {
                "success": False,
                "message": "Invalid Password"
            }

        token = jwt.encode(
            {
                "email": user["email"],
                "role": user["role"]
            },
            os.getenv("JWT_SECRET"),
            algorithm="HS256"
        )

        return {
            "success": True,
            "token": token
        }