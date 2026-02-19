"""DM-OPS MCP server package.

Exposes DM-OPS capabilities as Model Context Protocol tools for use by
Claude Code, Claude agents, and any MCP-compatible client.

Transport: STDIO (standard for Claude Code integration).
Entry point: dmops.mcp.server:main  (script: dmops-mcp)

Tool groups (register pattern):
- dmops.mcp.tools.fg_reader  — Fantasy Grounds db.xml extraction

Future tool groups (Phase 2+):
- dmops.mcp.tools.canon       — Canon query and validation
- dmops.mcp.tools.simulation  — Deterministic simulation
- dmops.mcp.tools.prep        — Game prep generation
- dmops.mcp.tools.live        — Live DM session tools
"""
from __future__ import annotations
