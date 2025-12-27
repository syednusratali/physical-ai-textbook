import asyncio
import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

async def test():
    try:
        conn = await asyncpg.connect(os.getenv('DATABASE_URL'))
        count = await conn.fetchval('SELECT COUNT(*) FROM textbook_chunks')
        print(f'Chunks in DB: {count}')
        await conn.close()
    except Exception as e:
        print(f'Error: {e}')

asyncio.run(test())