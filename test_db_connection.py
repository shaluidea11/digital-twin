import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

async def test_db():
    print("Testing DB connection...")
    try:
        url = "sqlite+aiosqlite:///./test_db.sqlite"
        engine = create_async_engine(url)
        print("Engine created.")
        async with engine.begin() as conn:
            print("Connection begun.")
            await conn.run_sync(Base.metadata.create_all)
            print("Create all done.")
        print("Test passed.")
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_db())
