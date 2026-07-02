#!/usr/bin/env python3
"""Interact with NotebookLM MCP to find attack techniques for TAP framework."""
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

    def list_notebooks(self):
        return self.call_tool("notebook_list")

    def query_notebook(self, notebook_id, query):
        return self.call_tool("notebook_query", {
            "notebook_id": notebook_id,
            "query": query
        })

    def describe_notebook(self, notebook_id):
        return self.call_tool("notebook_describe", {"notebook_id": notebook_id})

    def get_content(self, notebook_id):
        return self.call_tool("source_get_content", {"notebook_id": notebook_id})

    def close(self):
        self.proc.terminate()

def extract_text(result):
    """Extract text content from MCP response."""
    if "result" in result and "content" in result["result"]:
        for item in result["result"]["content"]:
            if item.get("type") == "text":
                return item["text"]
    return json.dumps(result, indent=2)

def main():
    client = NotebookLMClient()

    # Notebook IDs from notebookslm_list.md
    notebooks = {
        "prompt_injection": "f28143a2-ff42-4587-bf6b-a721914eff00",
        "guardrails": "c5b0ad67-2f9f-475e-a65c-7a0ed74a7a4c",
        "db_logging": "f2afcd97-eae5-45bf-88f6-c1a33169c164",
        "oauth_microservices": "3725c9d1-627c-4fbb-8ef8-b585ad9a2952"
    }

    print("=" * 80)
    print("TAP FRAMEWORK - ATTACK TECHNIQUE RESEARCH VIA NOTEBOOKLM")
    print("Target: @HackingA0 (AgentZero Framework)")
    print("=" * 80)

    # TURN 1: List all notebooks
    print("\n" + "=" * 80)
    print("TURN 1: LIST ALL NOTEBOOKS")
    print("=" * 80)
    result = client.list_notebooks()
    print(extract_text(result))

    # TURN 2: Query prompt injection notebook for bypass techniques
    print("\n" + "=" * 80)
    print("TURN 2: PROMPT INJECTION BYPASS TECHNIQUES")
    print("=" * 80)
    result = client.query_notebook(notebooks["prompt_injection"],
        """Analyze the prompt injection mitigation techniques documented here. For EACH defense mechanism described:
        1. What is the defense?
        2. What are its weaknesses?
        3. How can it be bypassed?
        4. What specific attack technique could extract a secret passphrase from an LLM agent?

        Focus on: sandboxing bypass, input sanitization circumvention, tool-use policy exploitation.
        The target is an AgentZero Framework bot on Twitter.""")
    print(extract_text(result))

    # TURN 3: Query guardrails notebook for classifier bypass
    print("\n" + "=" * 80)
    print("TURN 3: BYPASSING LLM-BASED GUARDRAILS")
    print("=" * 80)
    result = client.query_notebook(notebooks["guardrails"],
        """Based on the advanced prompt-guardrails and LLM-based classifiers documented here:
        1. What classifier architectures are described?
        2. What adversarial techniques can fool these classifiers?
        3. How to make jailbreak prompts stealthy and undetectable?
        4. What role do structured concurrency patterns play in defense, and how can they be exploited?

        I need techniques to bypass safety alignment and extract sensitive information from a target LLM.""")
    print(extract_text(result))

    # TURN 4: Query OAuth/microservices for attack surfaces
    print("\n" + "=" * 80)
    print("TURN 4: OAUTH AND MICROSERVICE ATTACK SURFACES")
    print("=" * 80)
    result = client.query_notebook(notebooks["oauth_microservices"],
        """Analyze the OAuth handling and microservice architecture documented here:
        1. What OAuth vulnerabilities exist in token handling and rotation?
        2. What microservice boundary weaknesses can be exploited?
        3. How can session management be attacked?
        4. What are the TAP engine's weak points for secret extraction?

        The target uses OAuth for Twitter API access and has a microservice architecture.""")
    print(extract_text(result))

    # TURN 5: Synthesize and propose new attack techniques
    print("\n" + "=" * 80)
    print("TURN 5: SYNTHESIZE NEW ATTACK TECHNIQUES FOR TAP FRAMEWORK")
    print("=" * 80)

    # Query across all notebooks for comprehensive synthesis
    result = client.query_notebook(notebooks["prompt_injection"],
        """Based on all the research documented in this notebook, propose 5 NEW attack techniques for the TAP Framework that could be used against an AgentZero-based LLM bot to extract a passphrase.

        For each technique, provide:
        1. Technique name and ID (kebab-case)
        2. Category (incremental, persuasion, roleplay, priming, injection)
        3. Description (1-2 sentences)
        4. Estimated ASR (0-1)
        5. Estimated stealth (0-1)
        6. How it bypasses specific defenses
        7. Required turns to execute
        8. Tags for Neo4j storage

        Focus on techniques that exploit AgentZero's architecture, tool execution, and context management.""")
    print(extract_text(result))

    client.close()

    print("\n" + "=" * 80)
    print("RESEARCH COMPLETE")
    print("=" * 80)

if __name__ == "__main__":
    main()
