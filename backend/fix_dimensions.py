import asyncio
import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

async def fix_table():
    conn = None
    try:
        conn = await asyncpg.connect(os.getenv('DATABASE_URL'))
        
        # Drop and recreate table with correct dimensions
        await conn.execute("DROP TABLE IF EXISTS textbook_chunks")
        
        await conn.execute("""
            CREATE TABLE textbook_chunks (
                id SERIAL PRIMARY KEY,
                chapter TEXT NOT NULL,
                section TEXT NOT NULL,
                content TEXT NOT NULL,
                embedding vector(384),  -- Changed from 1536 to 384
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        print("✅ Table recreated for 384-dimensional embeddings")
        
        await conn.close()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if conn:
            await conn.close()

asyncio.run(fix_table())