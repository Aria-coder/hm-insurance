from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI, Request
from starlette.responses import JSONResponse
from app.core.config import settings
from app.core.logging import configure_logging, get_logger
from app.modules.chat_thread.exceptions import ChatThreadNotFound

# 日志配置
configure_logging(settings.logging.level)
# 获取日志记录器
logger = get_logger(__name__)

# 初始化生命周期钩子
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("项目正在启动中，正在初始化......")
    from app.infra.database import check_database, close_database
    try:
        # 1. 导入数据库管理函数，完成初始化
        await check_database()
        yield
    finally:
        # 2. 关闭数据库连接池
        await close_database()


# 初始化FastAPI
app = FastAPI(
    title=settings.app.name,
    debug=settings.app.debug,
    lifespan=lifespan
)

# 统一处理异常信息，发现是ChatThreadNotFoundError，返回对应的错误状态码和错误信息
@app.exception_handler(ChatThreadNotFound)
def handle_exception(request: Request, exec: Exception):
    logger.error(f"处理异常，请求路径：{request.url}，异常信息：{exec}")
    return JSONResponse(
        status_code=400,
        content={
            "code": "CHAT_THREAD_NOT_FOUND",
            "message":"会话不存在或者不属于当前用户"
        }
    )


from app.modules.product.router import router as product_router
from app.modules.chat_thread.router import router as chat_thread_router
app.include_router(product_router)
app.include_router(chat_thread_router)

# 测试接口
@app.get("/healthy", summary="健康监测接口")
async def health_check() -> dict[str, str]:
    logger.info("健康监测接口正常调用！")
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False
    )