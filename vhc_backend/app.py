from flask import Flask, jsonify
from config import mongo
from routes.user_routes import user_routes
from routes.water_intake_routes import water_bp
from routes.health_log_routes import health_bp
from routes.steps_routes import steps_bp
from routes.heart_rate_routes import heart_rate_bp
from routes.sleep_routes import sleep_bp
from routes.stress_routes import stress_bp
from routes.day_rating_route import day_rating_bp
import os
from dotenv import load_dotenv
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config["MONGO_URI"] = os.getenv("MONGO_URI", "mongodb://localhost:27017/vhc_db")

    mongo.init_app(app)

    app.register_blueprint(user_routes)
    app.register_blueprint(water_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(steps_bp)
    app.register_blueprint(heart_rate_bp)
    app.register_blueprint(sleep_bp)
    app.register_blueprint(stress_bp)
    app.register_blueprint(day_rating_bp)

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({"message": "Virtual Health Companion backend is running"})

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)