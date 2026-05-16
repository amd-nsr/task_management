from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.core.config import Settings


# Create Engine
engine = create_async_engine(
    url= Settings.database_url
)
# Create Session
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_ = AsyncSession,
    expire_on_commit=False
)
# DB factory method
async def get_db():
    async with AsyncSessionLocal as db_session:
        yield db_session
