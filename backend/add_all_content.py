import os 
from dotenv import load_dotenv 
import psycopg2 
 
load_dotenv() 
conn = psycopg2.connect(os.getenv('DATABASE_URL')) 
cursor = conn.cursor() 
 
# Clear existing content 
cursor.execute("DELETE FROM textbook_chunks") 
print("Cleared existing content") 
 
# Add Module 1: ROS 2 
 
Focus: Middleware for Robot Control 
 
This module introduces ROS 2 (Robot Operating System 2), the essential framework that acts as the "nervous system" for modern robots. 
 
Key Concepts: 
- ROS 2 Nodes, Topics, and Services: The fundamental communication patterns. 
- Bridging Python Agents to ROS: Using rclpy to connect AI logic to physical controllers. 
- Understanding URDF: The Unified Robot Description Format for defining humanoid robots. 
 
Learning Objective: 
cursor.execute("INSERT INTO textbook_chunks (chapter, section, content, embedding) VALUES (%s, %s, %s, %s)", ('module-1', 'ros2-fundamentals', module1_content, None)) 
