from sqlalchemy.ext.asyncio import AsyncSession

from app.modules import chat_thread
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