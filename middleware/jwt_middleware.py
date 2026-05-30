from functools import wraps
from flask import request
from flask import jsonify

import jwt
import os

from dotenv import load_dotenv

load_dotenv()


def token_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        token = None

        # Get token from headers
        if "Authorization" in request.headers:

            token = request.headers["Authorization"]

        # No token
        if not token:

            return jsonify({
                "success": False,
                "message": "Token is missing"
            }), 401

        try:

            # Decode JWT token
            data = jwt.decode(
                token,
                os.getenv("JWT_SECRET"),
                algorithms=["HS256"]
            )

            request.user = data

        except Exception as e:

            return jsonify({
                "success": False,
                "message": "Invalid Token"
            }), 401

        return f(*args, **kwargs)

    return decorated