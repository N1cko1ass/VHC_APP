from flask import jsonify
from datetime import datetime, timedelta
from config import mongo


def timestamp():
    return datetime.now()


def log_sleep(user_id, sleep_duration_min, sleep_quality, sleep_goal):
    try:
        sleep_collection = mongo.db.sleep

        sleep_entry = {
            "user_id": str(user_id),
            "sleep_duration_min": sleep_duration_min,
            "sleep_quality": sleep_quality,
            "sleep_goal": sleep_goal,
            "timestamp": timestamp()
        }

        sleep_collection.insert_one(sleep_entry)
        return jsonify({"message": "sleep logged successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_sleep(user_id, range_type="today"):
    try:
        sleep_collection = mongo.db.sleep

        now = datetime.now()
        user_id = str(user_id)

        if range_type == "today":
            start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif range_type == "week":
            start_date = now - timedelta(days=7)
        elif range_type == "month":
            start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        else:
            return jsonify({"error": "Invalid range type"}), 400

        records = list(sleep_collection.find(
            {"user_id": user_id, "timestamp": {"$gte": start_date}},
            {"_id": 0}
        ))

        for record in records:
            if isinstance(record.get("timestamp"), datetime):
                record["timestamp"] = record["timestamp"].strftime("%Y-%m-%d %H:%M:%S")

        return jsonify({"sleep": records}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500