class Workspace:

    def __init__(
        self,
        workspace_name,
        workspace_type,
        capacity,
        floor,
        status="available"
    ):

        self.workspace_name = workspace_name
        self.workspace_type = workspace_type
        self.capacity = capacity
        self.floor = floor
        self.status = status

    def to_dict(self):

        return {
            "workspace_name": self.workspace_name,
            "workspace_type": self.workspace_type,
            "capacity": self.capacity,
            "floor": self.floor,
            "status": self.status
        }