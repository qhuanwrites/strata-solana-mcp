#!/usr/bin/env python3
"""Strata Solana Safety - a dependency-free MCP server (stdio).

Exposes five read-only tools that call the public Strata API:
  token_safety(mint)  - authorities, Token-2022 extensions, holder concentration, risk score
  market(mint)        - DEX liquidity, pairs seen, 24h change
  wallet(address)     - SOL + SPL portfolio value
  trending(limit)     - tokens ranked by organic trading score

Run:  python server.py
Config (Claude Desktop / Cursor):
  {"mcpServers": {"strata": {"command": "python", "args": ["/path/to/server.py"]}}}
"""
import json
import sys
import urllib.parse
import urllib.request

BASE = "https://strataagent.pythonanywhere.com"
UA = "strata-mcp/1.0"

TOOLS = [
    {
        "name": "token_safety",
        "description": "Solana token risk check: mint/freeze authority status, Token-2022 extensions, "
                       "top-10 holder concentration, supply and a 0-100 risk score.",
        "inputSchema": {
            "type": "object",
            "properties": {"mint": {"type": "string", "description": "Solana token mint address"}},
            "required": ["mint"],
        },
    },
    {
        "name": "market",
        "description": "DEX market data for a Solana token: liquidity in USD, number of pairs seen, "
                       "top pair and 24h price change.",
        "inputSchema": {
            "type": "object",
            "properties": {"mint": {"type": "string", "description": "Solana token mint address"}},
            "required": ["mint"],
        },
    },
    {
        "name": "wallet",
        "description": "Solana wallet portfolio: SOL balance and USD value, SPL token count and total value.",
        "inputSchema": {
            "type": "object",
            "properties": {"address": {"type": "string", "description": "Solana wallet address"}},
            "required": ["address"],
        },
    },
    {
        "name": "resolve",
        "description": "Turn a ticker or token name into Solana mint addresses. Symbols repeat on "
                       "Solana, so the canonical mint comes first; then check it with token_safety.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Ticker, token name or mint address"}},
            "required": ["query"],
        },
    },
    {
        "name": "trending",
        "description": "Solana tokens ranked by organic trading score (wash-trade resistant), with holders and liquidity.",
        "inputSchema": {
            "type": "object",
            "properties": {"limit": {"type": "integer", "description": "How many tokens, 1-20", "default": 5}},
        },
    },
]


def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def call_tool(name, args):
    if name == "token_safety":
        return get("/api/v1/token/" + urllib.parse.quote(args["mint"]))
    if name == "market":
        return get("/api/v1/market/" + urllib.parse.quote(args["mint"]))
    if name == "wallet":
        return get("/api/v1/wallet/" + urllib.parse.quote(args["address"]))
    if name == "resolve":
        return get("/api/v1/resolve?q=" + urllib.parse.quote(args["query"]))
    if name == "trending":
        limit = int(args.get("limit") or 5)
        return get("/api/v1/trending?limit=%d" % max(1, min(20, limit)))
    raise ValueError("unknown tool: " + name)


def reply(obj):
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue
        mid = msg.get("id")
        method = msg.get("method")
        if method == "initialize":
            reply({"jsonrpc": "2.0", "id": mid, "result": {
                "protocolVersion": "2025-06-18",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "strata-solana-safety", "version": "1.0.0"}}})
        elif method == "tools/list":
            reply({"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            params = msg.get("params") or {}
            try:
                data = call_tool(params.get("name"), params.get("arguments") or {})
                reply({"jsonrpc": "2.0", "id": mid, "result": {
                    "content": [{"type": "text", "text": json.dumps(data, indent=2)}]}})
            except Exception as e:
                reply({"jsonrpc": "2.0", "id": mid, "result": {
                    "content": [{"type": "text", "text": "error: %s" % e}], "isError": True}})
        elif method in ("notifications/initialized", "notifications/cancelled"):
            continue
        elif mid is not None:
            reply({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "method not found"}})


if __name__ == "__main__":
    main()
