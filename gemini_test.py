import os
from google import genai

print("START")

api_key = os.getenv("GEMINI_API_KEY")
print("API KEY:", bool(api_key))

client = genai.Client(
    api_key=api_key,
    http_options={"timeout": 10000}
)

print("CLIENT CREATED")

print("ASKING GEMINI")

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Say hello in one short sentence."
)

print("RESPONSE RECEIVED")
print(response.text)
