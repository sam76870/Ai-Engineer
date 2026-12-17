from openai import OpenAI

class OpenAI(OpenAI):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = "http://learn-mux-cluster-proxy.learn-experience-platform.svc.cluster.local/openai-proxy/v1"
        self.max_retries=0

# ✅ No second import here — the custom class above stays active
client = OpenAI(api_key="<OPENAI_API_TOKEN>")
# Create a request to the Chat Completions endpoint
response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[
    {"role": "user", 
     "content": "Write a polite reply accepting an AI Engineer job offer."}]
)

print(response.choices[0].message.content)