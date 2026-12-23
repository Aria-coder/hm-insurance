from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.chat_thread.moduls import ChatThread
from .repository import ChatThreadRepository

class ChatThreadService:

    def __init__(self, session: AsyncSession):
        self.session = session
        self.chatThreadRepository = ChatThreadRepository(session)

    async def add(self, user_id: int, title: str) -> ChatThread:
        # 用上下文管理，开启事务，运行完成，自动commit，出现异常，自动rollback
        async with self.session.begin():
            # 创建对象
            chat_thread = ChatThread(user_id=user_id, title=title)
            await self.chatThreadRepository.add(chat_thread)
            return chat_thread

    async def list_by_user_id(self, user_id: int) -> list[ChatThread]:
        return await self.chatThreadRepository.list_by_user_id(user_id)