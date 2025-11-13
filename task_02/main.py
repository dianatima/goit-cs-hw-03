import os
from typing import List, Optional

from pymongo import MongoClient, errors
from pymongo.collection import Collection
from pymongo.database import Database
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "cats_db")
COLLECTION = os.getenv("COLLECTION", "cats")


def get_collection() -> Collection:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    try:
        client.admin.command("ping")
    except errors.PyMongoError as e:
        raise SystemExit(f"Не вдалося підключитися до MongoDB: {e}")
    db: Database = client[DB_NAME]
    col: Collection = db[COLLECTION]
    col.create_index("name", unique=True)
    return col


def read_all() -> List[dict]:
    """Отримати всі записи з колекції."""
    col = get_collection()
    return list(col.find({}, {"_id": 0}))


def read_by_name(name: str) -> Optional[dict]:
    """Отримати одного кота за ім’ям."""
    col = get_collection()
    doc = col.find_one({"name": name}, {"_id": 0})
    return doc


def create_cat(name: str, age: int, features: Optional[List[str]] = None) -> bool:
    """Створити нового кота."""
    col = get_collection()
    features = features or []
    try:
        col.insert_one({"name": name, "age": age, "features": features})
        return True
    except errors.DuplicateKeyError:
        print("Кіт з таким ім’ям вже існує.")
        return False


def update_age(name: str, new_age: int) -> bool:
    """Оновити вік кота за ім’ям."""
    col = get_collection()
    res = col.update_one({"name": name}, {"$set": {"age": new_age}})
    return res.matched_count == 1


def add_feature(name: str, feature: str) -> bool:
    """Додати нову характеристику до features."""
    col = get_collection()
    res = col.update_one({"name": name}, {"$addToSet": {"features": feature}})
    return res.matched_count == 1


def delete_by_name(name: str) -> bool:
    """Видалити запис за ім’ям тварини."""
    col = get_collection()
    res = col.delete_one({"name": name})
    return res.deleted_count == 1


def delete_all() -> int:
    """Видалити всі записи з колекції."""
    col = get_collection()
    res = col.delete_many({})
    return res.deleted_count


if __name__ == "__main__":
    # Тест
    try:
        create_cat("barsik", 3, ["ходить в капці"])
        update_age("barsik", 4)
        add_feature("barsik", "дає себе гладити")
        print("➡️ barsik:", read_by_name("barsik"))
    except SystemExit as e:
        print(e)
