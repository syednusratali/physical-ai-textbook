from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
import asyncpg

load_dotenv()

app = FastAPI(title="Physical AI Textbook Chatbot API - Async Test")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Async Chatbot API is running"}

@app.get("/test-db")
async def test_db():
    try:
        database_url = os.getenv('DATABASE_URL')
        conn = await asyncpg.connect(database_url)
        
        # Count chunks
        count = await conn.fetchval("SELECT COUNT(*) FROM textbook_chunks")
        
        await conn.close()
        
        return {
            "status": "connected",
            "chunks_count": count,
            "database": "working"
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)