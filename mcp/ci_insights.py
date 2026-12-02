"""Minimal MCP server that gives an agent read-only access to CI failures.

Setup:  pip install "mcp[cli]"   and   gh auth login
Wired into VS Code by .vscode/mcp.json.
"""
import subprocess

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ci-insights")


def _gh(*args: str) -> str:
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else f"gh error: {result.stderr.strip()}"


@mcp.tool()
def failed_runs(repo: str, limit: int = 5) -> str:
    """List the most recent failed GitHub Actions runs for a repository.

    Args:
        repo: Repository as owner/name, e.g. rthavti/agent-lab.
        limit: How many runs to return (max 20).
    """
    return _gh("run", "list", "-R", repo, "--status", "failure", "-L", str(min(limit, 20)),
               "--json", "databaseId,displayTitle,headBranch,workflowName,createdAt")


@mcp.tool()
def failed_log(repo: str, run_id: int, max_lines: int = 150) -> str:
    """Return the last lines of the failed-step logs for one workflow run.

    Args:
        repo: Repository as owner/name.
        run_id: The databaseId from failed_runs.
        max_lines: How many trailing log lines to return (max 400).
    """
    out = _gh("run", "view", str(run_id), "-R", repo, "--log-failed")
    return "\n".join(out.splitlines()[-min(max_lines, 400):])


if __name__ == "__main__":
    mcp.run()
