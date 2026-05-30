from flask import Blueprint
from flask import request
from flask import jsonify

from services.booking_service import BookingService
from middleware.jwt_middleware import token_required

booking_bp = Blueprint(
    "booking_bp",
    __name__
)


# Create Booking
@booking_bp.route("/create", methods=["POST"])
@token_required
def create_booking():

    data = request.json

    user_email = request.user["email"]

    result = BookingService.create_booking(
        data,
        user_email
    )

    return jsonify(result)


# Get All Bookings
@booking_bp.route("/all", methods=["GET"])
@token_required
def get_all_bookings():

    result = BookingService.get_all_bookings()

    return jsonify(result)


# Cancel Booking
@booking_bp.route("/cancel", methods=["DELETE"])
@token_required
def cancel_booking():

    data = request.json

    result = BookingService.cancel_booking(data)

    return jsonify(result)