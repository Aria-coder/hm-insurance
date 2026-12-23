from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.chat_thread.moduls import ChatThread
from .exceptions import ChatThreadNotFound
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

    async def rename(self, user_id: int, id: UUID, title: str) -> ChatThread:
        async with self.session.begin():
            # 1. 查询会话，校验会话是否属于当前用户
            chat_thread = await self.chatThreadRepository.required_owner(user_id, id)

            # 为None，说明不存在，或者不属于当前用户，抛出异常
            # raise: 就是指扔出去一个异常，代码会立刻终止，结束运行，把异常扔给调用者
            if not chat_thread:
                raise ChatThreadNotFound

            # 2. 修改标题
            chat_thread.title = title

            # 3. 刷新数据
            await self.session.flush();
            await self.session.refresh(chat_thread)

        # 4. 返回结果
        return chat_thread

    async def delete(self, thread_id: UUID, user_id: int) -> None:
        async with self.session.begin():
            thread = await self.chatThreadRepository.required_owner(user_id, thread_id)
            if not thread:
                raise ChatThreadNotFound

            await self.chatThreadRepository.delete(thread)