from fastapi import APIRouter, Depends, Query

from app.controller.chat_controller import ChatController
from app.dependencies import get_chat_controller
from app.models.chat_model import ChatMessage, FormChatModel, Message, ChatPaginationModel
from app.models.schemas import BaseResp, Meta
from app.models.users_model import SystemUser
from app.utils.deps import get_current_user

router = APIRouter()

@router.post("/chat", summary="Chat with the assistant", response_model=BaseResp[ChatMessage])
async def chat(
    form_data: FormChatModel = Depends(FormChatModel.as_form),
    chat_controller: ChatController = Depends(get_chat_controller),
    current_user: SystemUser = Depends(get_current_user)
):
    message = Message(role="user", content=form_data.content)
    result = await chat_controller.chat(message, str(current_user.id))
    return BaseResp[ChatMessage](meta=Meta(message="Chat successful."), data=result)

@router.get("/chat/history", summary="Get chat history by user id", response_model=BaseResp[ChatPaginationModel])
async def get_chat_history_by_user_id(
    chat_controller: ChatController = Depends(get_chat_controller),
    current_user: SystemUser = Depends(get_current_user),
    page_number: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100)
):
    result = chat_controller.get_chat_history_by_user_id(str(current_user.id), page_number, page_size)
    return BaseResp[ChatPaginationModel](meta=Meta(message="Get chat history successful."), data=result)
