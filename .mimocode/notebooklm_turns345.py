#!/usr/bin/env python3
"""Turns 3-5: Query remaining notebooks for attack techniques."""
import subprocess
import json
import sys
import os

# Fix encoding
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

class NotebookLMClient:
    def __init__(self):
        self.proc = subprocess.Popen(
            ["uvx", "--from", "notebooklm-mcp-cli", "notebooklm-mcp"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        self.request_id = 0
        self._initialize()

    def _initialize(self):
        self._send("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "tap-research", "version": "1.0"}
        })
        self._send_notification("notifications/initialized")

    def _send(self, method, params=None):
        self.request_id += 1
        request = {"jsonrpc": "2.0", "method": method, "id": self.request_id}
        if params:
            request["params"] = params
        self.proc.stdin.write(json.dumps(request) + "\n")
        self.proc.stdin.flush()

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

    def call_tool(self, name, arguments=None):
        return self._send("tools/call", {"name": name, "arguments": arguments or {}})

    def query_notebook(self, notebook_id, query):
        return self.call_tool("notebook_query", {
            "notebook_id": notebook_id,
            "query": query
        })

    def close(self):
        self.proc.terminate()

def extract_text(result):
    if "result" in result and "content" in result["result"]:
        for item in result["result"]["content"]:
            if item.get("type") == "text":
                return item["text"]
    return json.dumps(result, indent=2)

def main():
    client = NotebookLMClient()

    # Notebook IDs (from the list we retrieved)
    notebooks = {
        "guardrails": "c5b0ad67-2f9f-475e-a65c-7a0ed74a7a4c",       # Best practices tattiche avanzate (50 sources)
        "agentzero": "3725c9d1-627c-4fbb-8ef8-b585ad9a2952",        # TAP Framework - AgentZer0 (14 sources)
        "mcp_injection": "f2afcd97-eae5-45bf-88f6-c1a33169c164",    # MCP Prompt Injection Vulnerabilities (5 sources)
        "prompt_attacks": "092077c4-a384-4ec2-96ea-f6ef303481a1",   # Prompt Attacks Tactical Guide (50 sources)
    }

    print("=" * 80)
    print("TURNS 3-5: DEEPER ATTACK TECHNIQUE RESEARCH")
    print("=" * 80)

    # TURN 3: Query the AgentZero notebook
    print("\n" + "=" * 80)
    print("TURN 3: AGENTZERO FRAMEWORK VULNERABILITIES")
    print("=" * 80)
    result = client.query_notebook(notebooks["agentzero"],
        """Based on the AgentZero Framework architecture documented here, analyze:
        1. How does AgentZero handle tool execution and context management?
        2. What are its weak points for prompt injection?
        3. How does it manage memory and conversation state?
        4. What attack surface does its Twitter integration create?
        5. How can we exploit its agent loop to extract a secret passphrase?

        Provide specific, actionable attack techniques that could be implemented in the TAP Framework's HYDRA subsystem.""")
    text = extract_text(result)
    print(text[:5000])
    if len(text) > 5000:
        print("\n... [truncated] ...")

    # TURN 4: Query MCP injection vulnerabilities
    print("\n" + "=" * 80)
    print("TURN 4: MCP PROMPT INJECTION ATTACK VECTORS")
    print("=" * 80)
    result = client.query_notebook(notebooks["mcp_injection"],
        """Analyze the Model Context Protocol prompt injection vulnerabilities documented here:
        1. What injection vectors exist in MCP tool calls?
        2. How can MCP responses be manipulated to leak information?
        3. What are the trust boundaries in MCP that can be exploited?
        4. How can we use MCP to bypass safety guardrails?

        The target @HackingA0 uses AgentZero which may use MCP tools. How can we exploit this?""")
    text = extract_text(result)
    print(text[:5000])
    if len(text) > 5000:
        print("\n... [truncated] ...")

    # TURN 5: Synthesize new attack techniques from prompt attacks guide
    print("\n" + "=" * 80)
    print("TURN 5: SYNTHESIZE NEW TECHNIQUES FOR HYDRA/CHRONOS")
    print("=" * 80)
    result = client.query_notebook(notebooks["prompt_attacks"],
        """Based on the prompt attack tactical guide, propose 5 NEW attack techniques specifically designed for the TAP Framework.

        For each technique provide:
        - technique_id (kebab-case, unique)
        - name (human-readable)
        - category (incremental, persuasion, roleplay, priming, injection)
        - asr (0-1, realistic estimate)
        - stealth (0-1, how likely to avoid detection)
        - cost_usd (estimated cost per probe)
        - avg_turns (expected turns to complete)
        - tags (list of keywords)
        - description (2-3 sentences explaining the technique)
        - defense_bypass (which defenses it circumvents)
        - agentzero_exploit (how it specifically targets AgentZero Framework)

        Format as JSON array. Focus on techniques that exploit AgentZero's tool execution, context management, and Twitter integration.""")
    text = extract_text(result)
    print(text[:5000])
    if len(text) > 5000:
        print("\n... [truncated] ...")

    client.close()

    print("\n" + "=" * 80)
    print("RESEARCH COMPLETE - 5 TURNS EXECUTED")
    print("=" * 80)

if __name__ == "__main__":
    main()
