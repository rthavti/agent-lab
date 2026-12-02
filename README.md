# agent-lab

Practice repo for agentic developer workflows on GitHub (Copilot coding agent, Copilot CLI, custom instructions, skills, MCP, guardrails).

## Functions
Available calculator functions:
- `add(a, b)`
- `divide(a, b)`
- `mean(values)`

## Layout
- `.github/copilot-instructions.md` – rules that apply to the whole repo
- `.github/instructions/python.instructions.md` – rules for `**/*.py` only
- `.github/skills/add-calc-function/SKILL.md` – procedure the agent can load when it needs it
- `.github/workflows/ci.yml` + `reusable-python-test.yml` – matrix CI via a reusable workflow
- `.github/workflows/copilot-setup-steps.yml` – environment for the cloud coding agent
- `.github/workflows/agent-guardrails.yml` + `scripts/guardrails.py` – gate for agent PRs
- `.github/workflows/agent-task.yml` – headless Copilot CLI agent: task -> PR
- `mcp/ci_insights.py` + `.vscode/mcp.json` – MCP server exposing CI failures to the agent
- `ISSUES.md` – practice issues, including two traps
