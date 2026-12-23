from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.modules.chat_thread.moduls import ChatThread

class ChatThreadRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    # async def add(self, user_id: int, title: str) -> ChatThread:
    #     chat_thread = ChatThread(user_id=user_id, title=title)
    #     self.session.add(chat_thread)
    #     return chat_thread

    async def add(self, chat_thread: ChatThread):
        self.session.add(chat_thread)

    async def list_by_user_id(self, user_id: int) -> list[ChatThread]:
        threads = await self.session.scalars(
            select(ChatThread).where(ChatThread.user_id == user_id)
            .order_by(
                ChatThread.updated_at.desc(),
                ChatThread.created_at.desc()
            )
        )
        return threads.all()

    async def required_owner(self, user_id: int, id: int) -> ChatThread:
        # 校验指定会话是否属于指定用户
        threads = await self.session.scalar(
            select(ChatThread).where(ChatThread.user_id == user_id, ChatThread.id == id)
        )
        return threads;