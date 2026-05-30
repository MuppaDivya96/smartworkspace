class Booking:

    def __init__(
        self,
        workspace_name,
        user_email,
        booking_date,
        start_time,
        end_time,
        booking_status="confirmed"
    ):

        self.workspace_name = workspace_name
        self.user_email = user_email
        self.booking_date = booking_date
        self.start_time = start_time
        self.end_time = end_time
        self.booking_status = booking_status

    def to_dict(self):

        return {
            "workspace_name": self.workspace_name,
            "user_email": self.user_email,
            "booking_date": self.booking_date,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "booking_status": self.booking_status
        }