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
        
        # Simple keyword search (since embeddings have dimension mismatch)
        question = chat_request.question.lower()
        cursor.execute("""
            SELECT content, chapter, section 
            FROM textbook_chunks 
            WHERE LOWER(content) LIKE %s 
            LIMIT 3
        """, (f'%{question}%',))
        
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        
        if results:
            context = "\n".join([f"{row['content'][:300]}..." for row in results])
            sources = [{"chapter": row["chapter"], "section": row["section"]} for row in results]
            
            return {
                "answer": f"From the textbook:\n\n{context}",
                "sources": sources,
                "context_used": f"Found {len(results)} relevant chunks"
            }
        else:
            # Fallback: get any content
            conn = psycopg2.connect(database_url, cursor_factory=RealDictCursor)
            cursor = conn.cursor()
            cursor.execute("SELECT content, chapter, section FROM textbook_chunks LIMIT 2")
            results = cursor.fetchall()
            cursor.close()
            conn.close()
            
            if results:
                context = "\n".join([f"{row['content'][:200]}..." for row in results])
                return {
                    "answer": f"Here's some textbook content:\n\n{context}",
                    "sources": [{"chapter": row["chapter"], "section": row["section"]} for row in results],
                    "context_used": "General textbook content"
                }
            else:
                return {
                    "answer": "The textbook database is empty or not connected properly.",
                    "sources": [],
                    "context_used": "No content found"
                }
            
    except Exception as e:
        return {
            "answer": f"Error: {str(e)[:100]}",
            "sources": [],
            "context_used": "Error occurred"
        }