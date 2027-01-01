# AI Agent Journey

My path from Java backend engineer to AI engineer, one commit per day.

## Progress

| Days | Topic | Certificate |
|---|---|---|
| 1-2 | Python fundamentals | Kaggle Python (Dec 22, 2026) |
| 3 | First Claude API calls, model choice and effort | Claude Platform 101 |
| 4 | Agent loop, tool use, tool runner, thinking, built-in tools, skills, my own MCP server | Claude Platform 101 |
| 5 | Managed agents, building with Claude Code | Claude Platform 101 (all 13 lessons done, quiz next) |

## What's in here

| File | What it shows |
|---|---|
| `day3/claude-platform/claudedemo.py` | A first call to the Messages API |
| `day3/claude-platform/buggycode.py` | A code review using a system prompt |
| `day3/claude-platform/model_choice.py` | Comparing effort levels on a bug report |
| `day3/claude-platform/agent_loop_trace.py` | An agent loop written by hand, printing every request and response |
| `day3/claude-platform/two_tools.py` | An agent that chooses between two tools |
| `day3/claude-platform/two_tools_runner.py` | The same agent using the SDK tool runner |
| `day3/claude-platform/road_trip.py` | An agent with adaptive thinking, printing block types and thinking tokens |
| `day3/claude-platform/builtin_tools.py` | Web search and code execution, run by Anthropic with no agent loop |
| `day3/claude-platform/status_report.py` | A custom skill that formats a daily status report, uploaded once and reused by ID |
| `day4/weather_server.py` | My own MCP server: a live weather tool that Claude Code can call |
| `day4/managed_agent.py` | A managed agent: Anthropic runs the loop in a sandbox, my code only streams events |
| `day4/weather_stub.py` | A stub I wrote, filled in by Claude Code, then reviewed from the diff |
| 5 | Managed agents, building with Claude Code | [Claude Platform 101](https://academy.claude.com/verify/bf4c35d85d80290863e1e5413168d5ba) (Jan 1, 2027) |

## What I learned

- A system prompt can cut output tokens sharply. One instruction took a reply from 49 tokens to 3.
- An agent is a loop: send messages, check the stop reason, run any tool requested, append the result, repeat.
- Claude fills in tool inputs from the meaning of the question. Asked about "the capital of Texas", it called the weather tool with "Austin".
- Thinking is adaptive. The same program used 0 thinking tokens on a simple question and over 3,000 on one with several constraints.
- Thinking does not guarantee a correct answer. Outputs still need checking.
- A tool's result decides how honest the answer can be. When my weather tool returned no sky conditions, Claude said it couldn't tell. After I added them, it answered fully.
- Tools are for my own systems, skills are for my procedures, and MCP is for other companies' services.
- With managed agents there is no loop in my code. I create an agent, an environment and a session, open the event stream first, then send a message and read what comes back.
- Delegating code to Claude Code only works if I can review the diff. It picked a larger model than the task needed because my prompt didn't name one.

## Next

Claude Platform 101 quiz, then Hugging Face Agents Course and Introduction to MCP.