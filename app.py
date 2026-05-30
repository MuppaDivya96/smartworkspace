from flask import Flask
from flask_cors import CORS

from config.database import Database

from routes.auth_routes import auth_bp
from routes.workspace_routes import workspace_bp
from routes.booking_routes import booking_bp

app = Flask(__name__)

CORS(app)

Database.connect()

# Register Routes
app.register_blueprint(
    auth_bp,
    url_prefix="/api/auth"
)

app.register_blueprint(
    workspace_bp,
    url_prefix="/api/workspace"
)

app.register_blueprint(
    booking_bp,
    url_prefix="/api/booking"
)

@app.route("/")
def home():

    return {
        "message": "Smart Workspace Booking System Running"
    }


if __name__ == "__main__":

    app.run(
        debug=True
    )