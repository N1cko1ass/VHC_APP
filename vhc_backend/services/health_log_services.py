from flask import jsonify
from datetime import date
from config import mongo


def today():
    return date.today().strftime("%Y-%m-%d")


def health_log(user_id, weight, height):
    try:
        health_log_collection = mongo.db.health_logs

        health_log_entry = {
            "user_id": str(user_id),
            "weight": weight,
            "height": height,
            "date": today()
        }

        health_log_collection.insert_one(health_log_entry)
        return jsonify({"message": "Health logged successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_health_log(user_id):
    try:
        health_log_collection = mongo.db.health_logs

        records = list(health_log_collection.find(
            {"user_id": str(user_id)}, {"_id": 0}
        ))

        return jsonify({"health_log": records}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500