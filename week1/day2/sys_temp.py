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
prompt = "Suggest me a name for my food company"

message_system = {
    "role": "system",
    "content": "You are a food expert and you are known for your food taste and quality. You are also known for your food company name suggestions."
}
messages = [message_system, {"role": role, "content": prompt}]
# we can also use temperature to control the creativity of the model by de
# temperature is a float between 0 and 1, where 0 is the most creative and 1 is the least creative
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=0.5
)
print(response.choices[0].message.content)