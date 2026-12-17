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
prompt1 = "Hi"

prompt2 = "Explain time travel in 100 words"
prompt3 = "Write a 1000 words Assay on ML"
for prompt in [prompt1, prompt2, prompt3]:
    messages = [{"role": role, "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=1000
    )


    print(f"prompt: {prompt}")
    print(f"total tokens: {response.usage.total_tokens}")
    print(f"prompt tokens: {response.usage.prompt_tokens}")
    print(f"completion tokens: {response.usage.completion_tokens}")
    print("-"*100)