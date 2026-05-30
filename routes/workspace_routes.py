from flask import Blueprint
from flask import request
from flask import jsonify

from services.workspace_service import WorkspaceService
from middleware.jwt_middleware import token_required

workspace_bp = Blueprint(
    "workspace_bp",
    __name__
)


# Create Workspace
@workspace_bp.route("/create", methods=["POST"])
@token_required
def create_workspace():

    data = request.json

    result = WorkspaceService.create_workspace(data)

    return jsonify(result)


# Get All Workspaces
@workspace_bp.route("/all", methods=["GET"])
@token_required
def get_all_workspaces():

    result = WorkspaceService.get_all_workspaces()

    return jsonify(result)

# Get Available Workspaces
@workspace_bp.route("/available", methods=["GET"])
@token_required
def get_available_workspaces():

    result = WorkspaceService.get_available_workspaces()

    return jsonify(result)