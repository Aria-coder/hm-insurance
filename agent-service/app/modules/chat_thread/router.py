from typing import Annotated

from fastapi import APIRouter, Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.database import get_session
from app.modules.chat_thread.service import ChatThreadService
from app.modules.chat_thread.schemes import ChatThreadResponse, ChatThreadCreate

router = APIRouter(prefix='/api/v1/chat-threads', tags=['会话管理接口'])


def get_service(session: AsyncSession = Depends(get_session)):
    # 获取 service
    return ChatThreadService(session)

@router.post('', response_model=ChatThreadResponse)
async def create_chat_thread(
        request: ChatThreadCreate,
        user_id: Annotated[int, Header(alias="X-User-Id")],
        service: ChatThreadService = Depends(get_service)
):
    # 创建会话
    return await service.add(user_id, request.title)