"""DM-OPS MCP server — entry point.

Runs a STDIO MCP server exposing DM-OPS tools to Claude Code and any
MCP-compatible client.

Usage (via script entry point)::

    uv run dmops-mcp

Claude Code configuration (add to MCP settings)::

    {
      "mcpServers": {
        "dmops": {
          "command": "uv",
          "args": ["run", "dmops-mcp"],
          "cwd": "<path to dnd5e_campaign_manager>"
        }
      }
    }

Adding new tool groups:
    1. Create dmops/mcp/tools/<group>.py with a register(app) function.
    2. Import and call register(app) below (see marked section).
"""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from dmops.mcp.tools import fg_reader

# ---------------------------------------------------------------------------
# Server definition
# ---------------------------------------------------------------------------

app = FastMCP(
    name="dmops",
    instructions=(
        "DM-OPS: Dungeon Master Operations Platform tools.\n\n"
        "Available capabilities:\n"
        "- Fantasy Grounds Unity campaign data extraction (dmops_fg_* tools)\n\n"
        "All tools accept absolute file paths. Campaign data is read-only — "
        "no FGU campaign files are modified."
    ),
)

# ---------------------------------------------------------------------------
# Register tool groups — add new groups here as they are implemented
# ---------------------------------------------------------------------------

fg_reader.register(app)

# [Phase 2+] canon.register(app)
# [Phase 2+] simulation.register(app)
# [Phase 2+] prep.register(app)
# [Phase 2+] live.register(app)

# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def main() -> None:
    """Start the DM-OPS MCP server with STDIO transport."""
    app.run(transport="stdio")


if __name__ == "__main__":
    main()
