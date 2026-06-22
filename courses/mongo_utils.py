# courses/mongo_utils.py
from pymongo import MongoClient
from datetime import datetime
import os

MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://mongodb:27017/')
client = MongoClient(MONGO_URL)
db = client['lms_db_mongo']

activity_logs = db['activity_logs']

def log_user_activity(user_id, username, action, endpoint):
    """Mencatat aktivitas ke MongoDB"""
    log_data = {
        "user_id": user_id,
        "username": username,
        "action": action,
        "endpoint": endpoint,
        "timestamp": datetime.utcnow()
    }
    activity_logs.insert_one(log_data)