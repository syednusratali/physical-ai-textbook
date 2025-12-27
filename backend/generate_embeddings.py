import os
import asyncio
import asyncpg
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from chunk_textbook import process_textbook

load_dotenv()

# Load the FREE embedding model
print("Loading AI model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("✅ Model loaded successfully")

async def store_chunks_in_db(chunks):
    """Store textbook chunks with embeddings in database"""
    conn = None
    try:
        # Connect to database
        conn = await asyncpg.connect(os.getenv("DATABASE_URL"))
        
        print(f"Storing {len(chunks)} chunks in database...")
        
        for i, chunk in enumerate(chunks):
            print(f"  Processing chunk {i+1}/{len(chunks)}...")
            
            # Generate embedding using FREE local model
            embedding = model.encode(chunk["content"])
            embedding_list = embedding.tolist()
            embedding_str = "[" + ",".join(str(x) for x in embedding_list) + "]"
            
            # Store in database
            await conn.execute("""
                INSERT INTO textbook_chunks (chapter, section, content, embedding)
                VALUES ($1, $2, $3, $4::vector)
            """, chunk["chapter"], chunk["section"], chunk["content"], embedding_str)
        
        print(f"Successfully stored {len(chunks)} chunks!")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if conn:
            await conn.close()

async def count_chunks_in_db():
    """Count how many chunks are already in database"""
    conn = None
    try:
        conn = await asyncpg.connect(os.getenv("DATABASE_URL"))
        count = await conn.fetchval("SELECT COUNT(*) FROM textbook_chunks")
        return count
    except Exception as e:
        print(f"Error counting chunks: {e}")
        return 0
    finally:
        if conn:
            await conn.close()

async def main():
    """Main function"""
    print("Checking database...")
    
    # Check existing chunks
    existing_count = await count_chunks_in_db()
    print(f"Found {existing_count} chunks already in database")
    
    if existing_count > 0:
        print("Database already has chunks. Skipping processing.")
        return
    
    # Process textbook and get chunks
    print("\nProcessing textbook content...")
    chunks = process_textbook()
    
    if not chunks:
        print("No chunks to process!")
        return
    
    # Store chunks with embeddings
    await store_chunks_in_db(chunks)
    
    print("\n✅ Done! Your textbook is now ready for AI search.")

if __name__ == "__main__":
    asyncio.run(main())