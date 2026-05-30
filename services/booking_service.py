from config.database import Database
from models.booking_model import Booking

from utils.time_utils import is_time_conflict

# CONNECT DATABASE
db = Database.connect()

# COLLECTIONS
booking_collection = db["bookings"]
workspace_collection = db["workspaces"]


class BookingService:

    @staticmethod
    def create_booking(data, user_email):

        existing_bookings = list(
            booking_collection.find({
                "workspace_name": data["workspace_name"],
                "booking_date": data["booking_date"]
            })
        )

        # Conflict Checking
        for booking in existing_bookings:

            conflict = is_time_conflict(
                booking["start_time"],
                booking["end_time"],
                data["start_time"],
                data["end_time"]
            )

            if conflict:

                return {
                    "success": False,
                    "message": "Time slot already booked"
                }

        booking = Booking(
            data["workspace_name"],
            user_email,
            data["booking_date"],
            data["start_time"],
            data["end_time"]
        )

        booking_collection.insert_one(
            booking.to_dict()
        )

        # Update Workspace Status
        workspace_collection.update_one(
            {
                "workspace_name": data["workspace_name"]
            },
            {
                "$set": {
                    "status": "occupied"
                }
            }
        )

        return {
            "success": True,
            "message": "Booking Confirmed"
        }

    @staticmethod
    def get_all_bookings():

        bookings = list(
            booking_collection.find(
                {},
                {"_id": 0}
            )
        )

        return {
            "success": True,
            "data": bookings
        }

    @staticmethod
    def cancel_booking(data):

        result = booking_collection.delete_one({
            "workspace_name": data["workspace_name"],
            "booking_date": data["booking_date"],
            "start_time": data["start_time"]
        })

        if result.deleted_count == 0:

            return {
                "success": False,
                "message": "Booking not found"
            }

        # Update Workspace Status
        workspace_collection.update_one(
            {
                "workspace_name": data["workspace_name"]
            },
            {
                "$set": {
                    "status": "available"
                }
            }
        )

        return {
            "success": True,
            "message": "Booking Cancelled"
        }