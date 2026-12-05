"""Read-only project MCP server (stdio transport).

Setup:
    pip install "mcp[cli]"
    PROJECT_ROOT=/path/to/your/project python project_mcp.py

Rule for stdio servers: never print() to stdout, it carries the protocol.
Use print(..., file=sys.stderr) for debugging.
"""
import os
import subprocess
from pathlib import Path

from mcp.server.mcpserver import MCPServer

ROOT = Path(os.environ.get("PROJECT_ROOT", "../../Downloads")).resolve()

MAX_FILE_CHARS = 20_000
MAX_TREE_ENTRIES = 300
BLOCKED_NAMES = {".git", ".ssh", "id_rsa", "id_ed25519"}
BLOCKED_SUFFIXES = {".pem", ".key"}
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules",
             ".mypy_cache", ".pytest_cache", ".idea"}

mcp = MCPServer("project")


# ---------- sandbox ----------

def _blocked(rel: Path) -> bool:
    """True if this relative path should never be exposed."""
    return (
        bool(set(rel.parts) & BLOCKED_NAMES)
        or rel.suffix in BLOCKED_SUFFIXES
        or rel.name.startswith(".env")
    )


def _safe(rel: str) -> Path:
    """Resolve a user-supplied path, rejecting escapes and secrets.

    resolve() follows symlinks, so a symlink pointing outside ROOT is caught too.
    """
    p = (ROOT / rel).resolve()
    if p != ROOT and ROOT not in p.parents:
        raise ValueError("path is outside the project root")
    if _blocked(p.relative_to(ROOT)):
        raise ValueError("path is blocked")
    return p


def _list_files() -> list[str]:
    """Tracked + untracked-but-not-ignored files; falls back to a plain walk."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT, capture_output=True, text=True, check=True, timeout=10,
        ).stdout.splitlines()
        return sorted(out)
    except (subprocess.SubprocessError, FileNotFoundError):
        files = []
        for dirpath, dirnames, filenames in os.walk(ROOT):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for name in filenames:
                files.append(str((Path(dirpath) / name).relative_to(ROOT)))
        return sorted(files)


# ---------- tools ----------

@mcp.tool()
def project_tree(subdir: str = ".", max_depth: int = 3) -> str:
    """List project files (respects .gitignore), limited by depth."""
    prefix = _safe(subdir).relative_to(ROOT)
    lines = []
    for f in _list_files():
        fp = Path(f)
        # parents of "a/b.py" are "a" and "."; this works for the root too
        if prefix not in fp.parents or _blocked(fp):
            continue
        if len(fp.relative_to(prefix).parts) > max_depth:
            continue
        lines.append(f)
    if len(lines) > MAX_TREE_ENTRIES:
        extra = len(lines) - MAX_TREE_ENTRIES
        lines = lines[:MAX_TREE_ENTRIES] + [f"... truncated, {extra} more"]
    return "\n".join(lines) or "(no files)"


@mcp.tool()
def read_files(paths: list[str]) -> str:
    """Read several project files in one call."""
    chunks = []
    for rel in paths:
        try:
            text = _safe(rel).read_text(errors="replace")
        except Exception as e:  # one bad path shouldn't kill the batch
            chunks.append(f"=== {rel} ===\nERROR: {e}")
            continue
        if len(text) > MAX_FILE_CHARS:
            extra = len(text) - MAX_FILE_CHARS
            text = text[:MAX_FILE_CHARS] + f"\n... truncated, {extra} more chars"
        chunks.append(f"=== {rel} ===\n{text}")
    return "\n\n".join(chunks)


# TODO (yours to write, same pattern: sandbox, cap output, one-line docstring):
#   search(pattern)        -> subprocess ripgrep with a result cap and a few context lines
#   git_diff()             -> `git diff` run in ROOT, truncated
#   last_run(lines=80)     -> tail of .mcp/last_run.log (run code as: python main.py 2>&1 | tee .mcp/last_run.log)
#   propose_patch(name, diff) -> write to .mcp/proposals/<name>.diff only, never to source files


if __name__ == "__main__":
    mcp.run()  # stdio by default
