import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")

client = anthropic.Anthropic()

ticket = "The dates in my exported report are all one day early. I am in Tokyo."

code = """
def export_date(local_datetime):
    utc_datetime = local_datetime.astimezone(timezone.utc)
    return utc_datetime.date()
"""

response = client.messages.create(
    model="claude-opus-5-6",
    output_config={"effort": "high"},
    max_tokens=16000,
    system="Find the most likely cause of the bug. Answer in two sentences. Do not suggest a fix.",
    messages=[{"role": "user", "content": ticket + "\n\n" + code}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

print(f"in: {response.usage.input_tokens}, out: {response.usage.output_tokens}")
print(response.usage.output_tokens_details.thinking_tokens)
