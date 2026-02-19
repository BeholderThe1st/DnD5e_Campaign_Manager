"""DM-OPS MCP tool groups.

Each module in this package exposes a ``register(app: FastMCP) -> None``
function. The main server calls each register() to attach all tools to the
shared FastMCP instance.

Adding a new tool group:
    1. Create dmops/mcp/tools/<group>.py with a register(app) function.
    2. Import and call register(app) in dmops/mcp/server.py.
"""
from __future__ import annotations
