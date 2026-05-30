from config.database import Database
from models.workspace_model import Workspace

db = Database.connect()

workspace_collection = db["workspaces"]


class WorkspaceService:

    @staticmethod
    def create_workspace(data):

        workspace = Workspace(
            data["workspace_name"],
            data["workspace_type"],
            data["capacity"],
            data["floor"]
        )

        workspace_collection.insert_one(
            workspace.to_dict()
        )

        return {
            "success": True,
            "message": "Workspace Created Successfully"
        }

    @staticmethod
    def get_all_workspaces():

        workspaces = list(
            workspace_collection.find(
                {},
                {"_id": 0}
            )
        )

        return {
            "success": True,
            "data": workspaces
        }
    
    @staticmethod
    def get_available_workspaces():

        workspaces = list(
            workspace_collection.find(
                {
                    "status": "available"
                },
                {"_id": 0}
            )
        )

        return {
            "success": True,
            "data": workspaces
        }