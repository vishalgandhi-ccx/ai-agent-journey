import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # reads your key from the file

client = anthropic.Anthropic()


buggy_code = """
def add(a, b):
    return a - b
"""

msg = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=2048,
    system="You are a terse senior code reviewer. Give feedback in one paragraph.",
    messages=[{"role": "user", "content": f"Review this code:\n{buggy_code}"}],
)

for block in msg.content:
    if block.type == "text":
        print(block.text)
