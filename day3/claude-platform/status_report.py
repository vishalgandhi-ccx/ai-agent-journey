from pathlib import Path

import anthropic
from anthropic.lib import files_from_dir
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY
client = anthropic.Anthropic()

SKILL_FOLDER = "status-report-skill"  # folder containing SKILL.md
SKILL_ID_FILE = Path("skill_id.txt")  # where the skill ID is remembered

# Upload the skill once. On later runs, reuse the saved ID.
if SKILL_ID_FILE.exists():
    skill_id = SKILL_ID_FILE.read_text().strip()
    print(f"Using saved skill: {skill_id}")
else:
    skill = client.skills.create(
        display_name="Status Report Generator",
        files=files_from_dir(SKILL_FOLDER),
    )
    skill_id = skill.id
    SKILL_ID_FILE.write_text(skill_id)
    print(f"Uploaded new skill: {skill_id}")

activity_log = """09:12 Refactored proposal sidebar
10:45 Kickoff meeting with Riverside Pavilion stakeholders
14:02 Added fact-check route
15:30 Waiting on legal review of MSA"""

response = client.messages.create(
    model="claude-opus-5",
    max_tokens=4096,
    container={
        "skills": [
            {
                "type": "custom",
                "skill_id": skill_id,
                "version": "latest",
            }
        ]
    },
    tools=[
        {
            "type": "code_execution_20250825",
            "name": "code_execution",
        }
    ],
    messages=[
        {
            "role": "user",
            "content": f"Generate the daily status report from this activity log:\n\n{activity_log}",
        }
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

print(f"Stop reason: {response.stop_reason}")
