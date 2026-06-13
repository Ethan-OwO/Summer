import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-3-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "你好，用繁體中文介紹你自己！"}
    ]
)

print(message.content[0].text)