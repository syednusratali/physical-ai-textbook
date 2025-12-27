import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"question": "What is Physical AI?"}
)

print("Status:", response.status_code)
print("Full response:", response.json())