import os 
from dotenv import load_dotenv 
import psycopg2 
 
load_dotenv() 
conn = psycopg2.connect(os.getenv('DATABASE_URL')) 
cursor = conn.cursor() 
 
content = "Module 2: The Digital Twin (Gazebo & Unity). Focus: Physics Simulation and Environment Building. This module covers Gazebo for physics simulation and Unity for high-fidelity rendering. Key Concepts: Simulating Physics, Sensor Simulation with LiDAR and cameras, Human-Robot Interaction in Unity." 
cursor.execute("INSERT INTO textbook_chunks (chapter, section, content, embedding) VALUES (%s, %s, %s, %s)", ('module-2', 'gazebo-unity', content, None)) 
 
# Add Module 3: NVIDIA Isaac 
content = "Module 3: The AI-Robot Brain (NVIDIA Isaac). Focus: Advanced Perception and Training. NVIDIA Isaac provides AI capabilities for robot perception. Includes Isaac Sim for photorealistic simulation, Isaac ROS for hardware-accelerated VSLAM, and Nav2 for path planning." 
cursor.execute("INSERT INTO textbook_chunks (chapter, section, content, embedding) VALUES (%s, %s, %s, %s)", ('module-3', 'nvidia-isaac', content, None)) 
 
conn.commit() 
print("Added 2 new modules to database!") 
 
cursor.close() 
conn.close() 
