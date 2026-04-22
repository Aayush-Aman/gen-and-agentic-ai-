from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()  # This specifically looks for the .env file and loads it
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o", 
    messages=[
        {"role": "system", "content": "You are a helpful and romantic assistant."},
        {"role": "user", "content": "Tell me how to propose a girl?"}
    ]
)
print(response.choices[0].message.content)