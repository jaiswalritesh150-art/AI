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
prompt1 = "hii"
prompt2 = "Suggest a name for my company"
prompt3 = "100 word on our company"

promppts = [prompt1, prompt2, prompt3]
message_system = {
    "role": "system",
    "content": "You are a helpful AI assistant."
}

for prompt in promppts:
    message_user = {
        "role": role,
        "content": prompt
    }

    messages = [message_system, message_user]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    usage = response.usage

    print(response.choices[0].message.content)
    print(f"Prompt Tokens: {usage.prompt_tokens}, Completion Tokens: {usage.completion_tokens}, Total Tokens: {usage.total_tokens} Finish reason: {response.choices[0].finish_reason}")
