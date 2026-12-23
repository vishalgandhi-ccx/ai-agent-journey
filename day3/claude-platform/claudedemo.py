import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # reads your key from the file

client = anthropic.Anthropic()

msg = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=2048,
    system="Answer in as few words as possible.",
    messages=[{"role": "user", "content": "Hello, Claude, what is 2+2"}],
)

print(msg.content[0].text)
print(msg.stop_reason)
print(msg.usage)
print(f"in: {msg.usage.input_tokens}, out: {msg.usage.output_tokens}")
