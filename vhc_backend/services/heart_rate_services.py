from flask import jsonify
from datetime import datetime, timedelta
from config import mongo


def heart_rate_log(user_id, heart_rate_bpm):
    try:
        heart_rate_collection = mongo.db.heart_rate

        heart_rate_entry = {
            "user_id": str(user_id),
            "heart_rate_bpm": heart_rate_bpm,
            "date": datetime.now()
        }

        heart_rate_collection.insert_one(heart_rate_entry)
        return jsonify({"message": "Heart Rate logged successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def get_heart_rate(user_id, range_type="today"):
    try:
        heart_rate_collection = mongo.db.heart_rate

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

        records = list(heart_rate_collection.find(
            {"user_id": user_id, "date": {"$gte": start_date}},
            {"_id": 0}
        ))

        for record in records:
            if isinstance(record.get("date"), datetime):
                record["date"] = record["date"].strftime("%Y-%m-%d %H:%M:%S")

        return jsonify({"heart_rate_log": records}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500