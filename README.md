# git-mcp

An MCP server that exposes common `git` commands as tools, built with [FastMCP](https://github.com/jlowin/fastmcp).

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
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python server.py
```

## Connect to Claude Desktop

Add this block to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "git-mcp": {
      "command": "python",
      "args": ["/absolute/path/to/server.py"]
    }
  }
}
```

Restart Claude Desktop — the git tools will appear automatically.
