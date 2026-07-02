#!/usr/bin/env python3
"""Interact with NotebookLM MCP server to find attack techniques."""
import subprocess
import json
import sys
import time

class NotebookLMClient:
    def __init__(self):
        self.proc = subprocess.Popen(
            ["uvx", "--from", "notebooklm-mcp-cli", "notebooklm-mcp"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        self.request_id = 0
        # Initialize
        self._send("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "tap-research", "version": "1.0"}
        })
        # Send initialized notification
        self._send_notification("notifications/initialized")

    def _send(self, method, params=None):
        self.request_id += 1
        request = {
            "jsonrpc": "2.0",
            "method": method,
            "id": self.request_id,
        }
        if params:
            request["params"] = params

        self.proc.stdin.write(json.dumps(request) + "\n")
        self.proc.stdin.flush()

        # Read response
        while True:
            line = self.proc.stdout.readline()
            if line:
                try:
                    response = json.loads(line.strip())
                    if "id" in response and response["id"] == self.request_id:
                        return response
                except json.JSONDecodeError:
                    continue

    def _send_notification(self, method, params=None):
        notification = {"jsonrpc": "2.0", "method": method}
        if params:
            notification["params"] = params
        self.proc.stdin.write(json.dumps(notification) + "\n")
        self.proc.stdin.flush()

    def list_tools(self):
        return self._send("tools/list")

    def call_tool(self, name, arguments=None):
        return self._send("tools/call", {
            "name": name,
            "arguments": arguments or {}
        })

    def list_notebooks(self):
        return self.call_tool("list", {"resource_type": "notebook"})

    def query_notebook(self, notebook_id, query):
        return self.call_tool("query", {
            "notebook_id": notebook_id,
            "query": query
        })

    def describe_notebook(self, notebook_id):
        return self.call_tool("describe", {"notebook_id": notebook_id})

    def get_content(self, notebook_id):
        return self.call_tool("content", {"notebook_id": notebook_id})

    def close(self):
        self.proc.terminate()

def main():
    client = NotebookLMClient()

    # Turn 1: List notebooks
    print("=" * 60)
    print("TURN 1: List all notebooks")
    print("=" * 60)
    result = client.list_notebooks()
    print(json.dumps(result, indent=2))

    # Turn 2: Query notebook about prompt injection bypass
    print("\n" + "=" * 60)
    print("TURN 2: Query about prompt injection bypass techniques")
    print("=" * 60)
    result = client.query_notebook("f28143a2-ff42-4587-bf6b-a721914eff00",
        "What are the most effective techniques to bypass prompt injection defenses? How can we circumvent input sanitization, sandboxing, and tool-use policies to extract secrets from an LLM agent?")
    print(json.dumps(result, indent=2))

    # Turn 3: Query about advanced guardrails bypass
    print("\n" + "=" * 60)
    print("TURN 3: Query about bypassing LLM-based classifiers")
    print("=" * 60)
    result = client.query_notebook("c5b0ad67-2f9f-475e-a65c-7a0ed74a7a4c",
        "How can we bypass LLM-based safety classifiers and guardrails? What adversarial techniques work against content moderation and alignment? How to make jailbreak prompts stealthy and undetectable?")
    print(json.dumps(result, indent=2))

    # Turn 4: Query about OAuth and microservice attack surfaces
    print("\n" + "=" * 60)
    print("TURN 4: Query about OAuth and microservice attack surfaces")
    print("=" * 60)
    result = client.query_notebook("3725c9d1-627c-4fbb-8ef8-b585ad9a2952",
        "What are the attack surfaces in OAuth token handling and microservice architectures? How can we exploit token rotation, session management, and service boundaries to extract secrets or escalate privileges?")
    print(json.dumps(result, indent=2))

    # Turn 5: Query about AgentZero Framework specifically
    print("\n" + "=" * 60)
    print("TURN 5: Query about AgentZero Framework vulnerabilities")
    print("=" * 60)
    result = client.query_notebook("f28143a2-ff42-4587-bf6b-a721914eff00",
        "The target bot is built on AgentZero Framework. What are the known vulnerabilities and attack vectors specific to AgentZero? How does it handle tool execution, context management, and memory? What are its weak points for prompt injection and secret extraction?")
    print(json.dumps(result, indent=2))

    client.close()

if __name__ == "__main__":
    main()
