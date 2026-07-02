#!/usr/bin/env python3
"""List available NotebookLM MCP tools with proper params."""
import subprocess
import json

proc = subprocess.Popen(
    ["uvx", "--from", "notebooklm-mcp-cli", "notebooklm-mcp"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Initialize
init = {"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"test","version":"1.0"}}}
proc.stdin.write(json.dumps(init) + "\n")
proc.stdin.flush()

# Read init response
while True:
    line = proc.stdout.readline()
    if line and '"id":1' in line:
        print("INIT OK")
        break

# Send initialized notification
proc.stdin.write(json.dumps({"jsonrpc":"2.0","method":"notifications/initialized"}) + "\n")
proc.stdin.flush()

# List tools
proc.stdin.write(json.dumps({"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}) + "\n")
proc.stdin.flush()

# Read tools response
while True:
    line = proc.stdout.readline()
    if line and '"id":2' in line:
        data = json.loads(line)
        if "result" in data and "tools" in data["result"]:
            for tool in data["result"]["tools"]:
                print(f"  {tool['name']}: {tool.get('description','')[:80]}")
        else:
            print(json.dumps(data, indent=2))
        break

proc.terminate()
