from flask import jsonify
from datetime import datetime, timedelta
from config import mongo


def timestamp():
    return datetime.utcnow()


def log_steps(user_id, steps_count, steps_goal):
    try:
        steps_collection = mongo.db.steps

        steps_entry = {
            "user_id": str(user_id),
            "steps_count": steps_count,
            "steps_goal": steps_goal,
            "timestamp": timestamp()
        }

        steps_collection.insert_one(steps_entry)
        return jsonify({"message": "Steps logged successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_steps(user_id, range_type="today"):
    try:
        steps_collection = mongo.db.steps

        now = datetime.utcnow()
        user_id = str(user_id)

        if range_type == "today":
            start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif range_type == "week":
            start_date = now - timedelta(days=7)
        elif range_type == "month":
            start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        else:
            return jsonify({"error": "Invalid range type"}), 400

        records = list(steps_collection.find(
            {"user_id": user_id, "timestamp": {"$gte": start_date}},
            {"_id": 0}
        ))

        for record in records:
            if isinstance(record.get("timestamp"), datetime):
                record["timestamp"] = record["timestamp"].strftime("%Y-%m-%d %H:%M:%S")

        steps_goal = next((record["steps_goal"] for record in records if "steps_goal" in record), 10000)

        return jsonify({"steps": records, "steps_goal": steps_goal}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500