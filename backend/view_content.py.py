import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
conn = psycopg2.connect(os.getenv('DATABASE_URL'))
cursor = conn.cursor()

# Get all content
cursor.execute('SELECT chapter, section, LEFT(content, 200) as preview FROM textbook_chunks')
rows = cursor.fetchall()

print(f"Total chunks: {len(rows)}")
print("\n" + "="*50)

for i, row in enumerate(rows):
    print(f"\nCHUNK {i+1}:")
    print(f"Chapter: {row[0]}")
    print(f"Section: {row[1]}")
    print(f"Preview: {row[2]}...")
    print("-"*30)

cursor.close()
conn.close()