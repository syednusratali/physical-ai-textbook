import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

async def create_tables():
    """Create the necessary tables for the chatbot"""
    conn = await asyncpg.connect(os.getenv("DATABASE_URL"))
    
    # Enable pgvector extension
    await conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
    
    # Create table for textbook chunks
    await conn.execute("""
        CREATE TABLE IF NOT EXISTS textbook_chunks (
            id SERIAL PRIMARY KEY,
            chapter TEXT NOT NULL,
            section TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding vector(1536),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    print("Tables created successfully")
    await conn.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(create_tables())