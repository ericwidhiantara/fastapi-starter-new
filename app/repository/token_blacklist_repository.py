from pymongo.database import Database


class TokenBlacklistRepository:
    def __init__(self, db: Database):
        self.db = db
        self.collection = self.db.get_collection("token_blacklist")

    def add_to_blacklist(self, token: str, expires_at: int):
        self.collection.insert_one({"token": token, "expires_at": expires_at})

    def is_token_blacklisted(self, token: str) -> bool:
        return self.collection.find_one({"token": token}) is not None