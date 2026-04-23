# git-mcp

An MCP server that exposes common `git` commands as tools, built with the [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (`mcp[cli]`).

## Tools

| Tool | What it does |
|---|---|
| `git_status` | Show working tree status |
| `git_log` | Show recent commits (default: last 10) |
| `git_diff` | Show unstaged (or staged) changes |
| `git_add` | Stage files |
| `git_commit` | Create a commit |
| `git_push` | Push to a remote |
| `git_pull` | Pull from a remote |
| `git_branch` | List branches or create a new one |
| `git_clone` | Clone a repository |

## Setup

```bash
# 1. Create and activate a virtual environment
uv venv
source .venv/bin/activate      # macOS / Linux
# .venv\Scripts\activate       # Windows

# 2. Install dependencies
uv pip install -r requirements.txt

# 3. Run the server
python server.py
```

> Install `uv` if you don't have it: `curl -LsSf https://astral.sh/uv/install.sh | sh`

## Inspect / Test with the Dev UI

```bash
mcp dev server.py --with "mcp[cli]"
```

The inspector opens in the browser and lets you call every tool manually — no Claude Desktop needed for quick testing.

## Connect to Claude Desktop

Add this block to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "git-mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/mcp-cli-assignment",
        "run",
        "server.py"
      ]
    }
  }
}
```

Restart Claude Desktop — the git tools will appear automatically.
