import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="Physical AI Textbook Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"message": "Chatbot API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/chat")
async def chat(chat_request: ChatRequest):
    """Chat endpoint with real database search"""
    try:
        # Connect to database
        database_url = os.getenv('DATABASE_URL')
        if database_url.startswith('postgres://'):
            database_url = database_url.replace('postgres://', 'postgresql://')

        conn = psycopg2.connect(database_url, cursor_factory=RealDictCursor)
        cursor = conn.cursor()

        question = chat_request.question.lower()
        
        # Direct keyword matching - SIMPLER IS BETTER
        if 'gazebo' in question or 'simulation' in question or 'physics' in question:
            cursor.execute("""
                SELECT content, chapter, section
                FROM textbook_chunks
                WHERE LOWER(content) LIKE '%gazebo%' OR chapter = 'module-2'
                LIMIT 2
            """)
        elif 'ros' in question or 'ros2' in question or 'robot operating' in question:
            cursor.execute("""
                SELECT content, chapter, section
                FROM textbook_chunks
                WHERE LOWER(content) LIKE '%ros%' OR chapter = 'module-1'
                LIMIT 2
            """)
        elif 'isaac' in question or 'nvidia' in question or 'perception' in question:
            cursor.execute("""
                SELECT content, chapter, section
                FROM textbook_chunks
                WHERE LOWER(content) LIKE '%isaac%' OR chapter = 'module-3'
                LIMIT 2
            """)
        elif 'hardware' in question or 'gpu' in question or 'requirements' in question:
            cursor.execute("""
                SELECT content, chapter, section
                FROM textbook_chunks
                WHERE chapter = 'hardware' OR LOWER(content) LIKE '%hardware%'
                LIMIT 2
            """)
        else:
            # General search
            cursor.execute("""
                SELECT content, chapter, section
                FROM textbook_chunks
                WHERE LOWER(content) LIKE %s
                LIMIT 2
            """, (f'%{question}%',))

        results = cursor.fetchall()
        cursor.close()
        conn.close()

        if results:
            context = "\n".join([f"{row['content'][:500]}..." for row in results])
            sources = [{"chapter": row["chapter"], "section": row["section"]} for row in results]
            
            return {
                "answer": f"From the textbook:\n\n{context}",
                "sources": sources,
                "context_used": f"Found {len(results)} relevant chunks"
            }
        else:
            return {
                "answer": "No matching content found in the textbook.",
                "sources": [],
                "context_used": "No matches found"
            }

    except Exception as e:
        return {
            "answer": f"Error: {str(e)[:100]}",
            "sources": [],
            "context_used": "Error occurred"
        }