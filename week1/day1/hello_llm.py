import os
from dotenv import load_dotenv
from pathlib import Path
from groq import Groq

envfile = load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt = "Do You know Shubham Pathak?"
messages = [{"role": role, "content": prompt}]

response = client.chat.completions.create(
    model=model,
    messages=messages
)
print(response.choices[0].message.content)
