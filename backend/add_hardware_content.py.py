import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
conn = psycopg2.connect(os.getenv('DATABASE_URL'))
cursor = conn.cursor()

# Add hardware requirements content
hardware_content = """
Hardware Requirements for Physical AI Course:
This course requires high-performance workstations with NVIDIA RTX GPUs (4070 Ti or higher), 64GB RAM, and Ubuntu 22.04. For the physical AI component, you need NVIDIA Jetson Orin Nano kits with Intel RealSense cameras. The course covers three hardware tiers: Digital Twin Workstations, Physical AI Edge Kits, and Robot Labs with options like Unitree Go2 or G1 humanoids.
"""

cursor.execute("""
    INSERT INTO textbook_chunks (chapter, section, content, embedding) 
    VALUES (%s, %s, %s, %s)
""", ('hardware', 'requirements', hardware_content, None))

conn.commit()
print("Added hardware content to database!")

cursor.close()
conn.close()