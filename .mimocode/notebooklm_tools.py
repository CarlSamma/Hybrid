#!/usr/bin/env python3
"""List available NotebookLM MCP tools."""
import subprocess
import json

def send_and_receive(request):
    proc = subprocess.Popen(
        ["uvx", "--from", "notebooklm-mcp-cli", "notebooklm-mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    stdout, stderr = proc.communicate(input=json.dumps(request) + "\n", timeout=30)
    return stdout

# Initialize
init_request = {
    "jsonrpc": "2.0",
    "method": "initialize",
    "id": 1,
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test", "version": "1.0"}
    }
}
print("INIT:", send_and_receive(init_request))

# List tools
tools_request = {
    "jsonrpc": "2.0",
    "method": "tools/list",
    "id": 2
}
print("\nTOOLS:", send_and_receive(tools_request))
