import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URL = os.getenv("MONGODB_URL")
DB_NAME = os.getenv("DATABASE_NAME")
if not MONGO_URL or not DB_NAME:
    raise Exception("MONGODB_URL, DATABASE_NAME must be set in the environment or .env file")

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

def get_db():
    return db
