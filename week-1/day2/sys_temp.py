
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable not set")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role = "user"
prompt = "Suggest a name for my company "

message_system = {
    "role": "system",
    "content": "You are my brand manager who suggest name for my food company"
}

message_user = {
    "role": role,   
    "content": prompt
}

messages = [message_system, message_user]

response = client.chat.completions.create(
    model=model,
    messages=messages
)

print(response.choices[0].message.content)
