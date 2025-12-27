import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

async def test():
    try:
        url = os.getenv("DATABASE_URL")
        print(f"Connecting to: {url[:50]}...")
        
        conn = await asyncpg.connect(url)
        version = await conn.fetchval('SELECT version()')
        print(f"Success! PostgreSQL: {version[:50]}")
        
        # Check if table exists
        exists = await conn.fetchval(
            "SELECT EXISTS(SELECT FROM information_schema.tables WHERE table_name = 'textbook_chunks')"
        )
        print(f"Table exists: {exists}")
        
        await conn.close()
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")

import asyncio
asyncio.run(test())