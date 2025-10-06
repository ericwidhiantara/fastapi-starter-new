import re
import uuid
from datetime import datetime
from typing import List

import ollama

from app.models.chat_model import ChatMessage, Message
from app.repository.chat_repository import ChatRepository


class ChatService:

    def __init__(self, chat_repo: ChatRepository):
        self.chat_repo = chat_repo

    async def chat(self, model: str, messages: List[Message], stream: bool, user_id: str):
        response = ollama.chat(
            model=model,
            messages=[msg.model_dump() for msg in messages],
            stream=stream,
        )

        ai_response_message = response['message']['content']
        # Remove <think> tags
        ai_response_message = re.sub(r'<think>.*?</think>', '', ai_response_message, flags=re.DOTALL).strip()

        chat_message = ChatMessage(
            id=str(uuid.uuid4()),
            role="",
            message=messages[0].content,
            content=messages[0].content,
            user_id=user_id,
            ai_response_message=ai_response_message,
            created_at=int(datetime.now().timestamp())
        )

        self.chat_repo.insert_one(chat_message.model_dump(by_alias=True))

        return chat_message

    def get_chat_history_by_user_id(self, user_id: str, page_number: int, page_size: int):
        skip = (page_number - 1) * page_size
        chats = self.chat_repo.find({"user_id": user_id}, sort_field="created_at", sort_order=-1, skip=skip, limit=page_size)
        total = self.chat_repo.count_documents({"user_id": user_id})
        total_pages = (total + page_size - 1) // page_size

        return {
            "page_number": page_number,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
            "chats": [ChatMessage(**chat) for chat in chats]
        }
