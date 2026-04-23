import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("git-mcp")


def _run(args: list[str], cwd: str = ".") -> str:
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip() or result.stderr.strip()


@mcp.tool()
def git_status(path: str = ".") -> str:
    """Show the working tree status for the repo at the given path."""
    return _run(["git", "status"], cwd=path)


@mcp.tool()
def git_log(path: str = ".", max_count: int = 10) -> str:
    """Show the last N commits for the repo at the given path."""
    return _run(["git", "log", f"--max-count={max_count}", "--oneline"], cwd=path)


@mcp.tool()
def git_diff(path: str = ".", staged: bool = False) -> str:
    """Show unstaged changes (or staged changes if staged=True)."""
    args = ["git", "diff"]
    if staged:
        args.append("--staged")
    return _run(args, cwd=path)


@mcp.tool()
def git_add(files: list[str], path: str = ".") -> str:
    """Stage one or more files. Pass ['.'] to stage everything."""
    return _run(["git", "add"] + files, cwd=path)


@mcp.tool()
def git_commit(message: str, path: str = ".") -> str:
    """Create a commit with the given message."""
    return _run(["git", "commit", "-m", message], cwd=path)


@mcp.tool()
def git_push(remote: str = "origin", branch: str = "main", path: str = ".") -> str:
    """Push the current branch to the given remote."""
    return _run(["git", "push", remote, branch], cwd=path)


@mcp.tool()
def git_pull(remote: str = "origin", branch: str = "main", path: str = ".") -> str:
    """Pull the latest changes from the given remote branch."""
    return _run(["git", "pull", remote, branch], cwd=path)


@mcp.tool()
def git_branch(path: str = ".", new_branch: str = "") -> str:
    """List all branches, or create a new branch if new_branch is provided."""
    if new_branch:
        return _run(["git", "checkout", "-b", new_branch], cwd=path)
    return _run(["git", "branch", "-a"], cwd=path)


@mcp.tool()
def git_clone(url: str, destination: str = ".") -> str:
    """Clone a repository from the given URL into destination."""
    return _run(["git", "clone", url, destination])


if __name__ == "__main__":
    mcp.run()
