#!/usr/bin/env python3
"""
Main entry point for running the Kaggle MCP Server as a module.
"""

from .server import mcp

def run():
    """Run the MCP server."""
    mcp.run()

if __name__ == "__main__":
    run()