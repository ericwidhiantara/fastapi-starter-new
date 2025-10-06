from app.models.chat_model import ChatMessage, Message
from app.services.chat_service import ChatService


class ChatController:

    def __init__(self, chat_service: ChatService):
        self.chat_service = chat_service

    async def chat(self, message: Message, user_id: str) -> ChatMessage:
        ollama_response = await self.chat_service.chat(
            model="deepseek-r1",
            messages=[message],
            stream=False,
            user_id=user_id
        )

        return ollama_response

    def get_chat_history_by_user_id(self, user_id: str, page_number: int, page_size: int):
        return self.chat_service.get_chat_history_by_user_id(user_id, page_number, page_size)
