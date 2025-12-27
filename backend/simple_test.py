import os
from dotenv import load_dotenv

load_dotenv()

print("Testing database connection...")
print("DATABASE_URL exists:", "DATABASE_URL" in os.environ)
print("URL starts with:", os.getenv("DATABASE_URL", "")[:50] + "...")