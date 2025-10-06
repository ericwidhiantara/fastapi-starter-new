from typing import Optional, List

from fastapi import Form
from pydantic import BaseModel


class Message(BaseModel):
    role: str
    content: str
    user_id: Optional[str] = None

class ChatMessage(BaseModel):
    id: str
    role: str
    message: str
    content: str
    user_id: str
    ai_response_message: str
    created_at: int

class ChatPaginationModel(BaseModel):
    page_number: int
    page_size: int
    total: int
    total_pages: int
    chats: List[ChatMessage]



class FormChatModel(BaseModel):
    content: str

    @classmethod
    def as_form(
        cls,
        content: str = Form(..., description="The content of the message."),
    ) -> 'FormChatModel':
        return cls(content=content)

