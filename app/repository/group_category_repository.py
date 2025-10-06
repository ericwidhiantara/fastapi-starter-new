from typing import Any, Dict, List, Optional

from pymongo.database import Database


class GroupCategoryRepository:
    def __init__(self, db: Database):
        self.collection = db["group_categories"]

    def find_one(self, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        return self.collection.find_one(query)

    def insert_one(self, document: Dict[str, Any]):
        self.collection.insert_one(document)

    def update_one(self, query: Dict[str, Any], update: Dict[str, Any]):
        self.collection.update_one(query, update)

    def delete_one(self, query: Dict[str, Any]):
        self.collection.delete_one(query)

    def find(self, query: Dict[str, Any] = None, sort_field: str = None, sort_order: int = -1, skip: int = 0, limit: int = 0) -> List[Dict[str, Any]]:
        if query is None:
            query = {}
        cursor = self.collection.find(query)
        if sort_field:
            cursor = cursor.sort(sort_field, sort_order)
        if skip > 0:
            cursor = cursor.skip(skip)
        if limit > 0:
            cursor = cursor.limit(limit)

        return list(cursor)

    def count_documents(self, query: Dict[str, Any]) -> int:
        return self.collection.count_documents(query)
