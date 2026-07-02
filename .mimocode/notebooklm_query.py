#!/usr/bin/env python3
"""Query NotebookLM MCP server for attack techniques."""
import subprocess
import json
import sys

def send_mcp_command(command, args=None):
    """Send a JSON-RPC command to the MCP server and get response."""
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "id": 1,
        "params": {
            "name": command,
            "arguments": args or {}
        }
    }

    proc = subprocess.Popen(
        ["uvx", "--from", "notebooklm-mcp-cli", "notebooklm-mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    stdout, stderr = proc.communicate(input=json.dumps(request) + "\n", timeout=30)
    return stdout, stderr

def main():
    if len(sys.argv) < 2:
        print("Usage: python notebooklm_query.py <command> [args...]")
        print("Commands: list, query, describe, content")
        sys.exit(1)

    command = sys.argv[1]
    args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}

    stdout, stderr = send_mcp_command(command, args)
    print("STDOUT:", stdout)
    if stderr:
        print("STDERR:", stderr)

if __name__ == "__main__":
    main()
