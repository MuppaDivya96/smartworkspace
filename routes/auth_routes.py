from flask import Blueprint
from flask import request
from flask import jsonify

from services.auth_service import AuthService

auth_bp = Blueprint(
    "auth_bp",
    __name__
)


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.json

    result = AuthService.register(data)

    return jsonify(result)


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.json

    result = AuthService.login(data)

    return jsonify(result)