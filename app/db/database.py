from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database URL - update with your credentials
from app.config.config import settings
DATABASE_URL = settings.database_url

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=True)

# Create async session maker
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base class for models
Base = declarative_base()

async def get_db():
    """
    Dependency function that yields db sessions.
    """
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    """
    Initialize database tables.
    """
    async with engine.begin() as conn:
        from app.models.user import Base
        await conn.run_sync(Base.metadata.create_all)
