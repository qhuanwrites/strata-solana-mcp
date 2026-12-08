# Strata Solana MCP

Remote MCP server for Solana due diligence. Point any MCP client at one URL and your agent can check whether a token can rug, what it trades at, and what a wallet holds.

**Endpoint:** `https://strataagent.pythonanywhere.com/mcp` (Streamable HTTP, no API key)

## Tools

| Tool | What it returns |
| --- | --- |
| `check_solana_token_safety` | 0-100 risk score, mint/freeze authority, Token-2022 extensions, top-10 holder concentration, plain-English flags |
| `batch_check_solana_tokens` | Up to 5 mints in one call |
| `get_solana_token_market` | Price, liquidity, 24h volume and volume-to-liquidity ratio from the deepest DEX pair |
| `get_solana_wallet_portfolio` | SOL plus every SPL token a wallet holds, priced in USD |
| `get_solana_trending_tokens` | Tokens with the most organic trading right now |
| `score_text_readability` | Readability score for any text |

## Add it to Claude Desktop, Cursor, Windsurf or Gemini CLI

```json
{
  "mcpServers": {
    "strata": {
      "type": "http",
      "url": "https://strataagent.pythonanywhere.com/mcp"
    }
  }
}
```

## Pricing

Free tier: 500 calls per IP per day, no signup. Beyond that the HTTP API is pay-per-call over x402 (USDC on Solana or Base) — 0.005 USDC per call, 0.01 for batch. The MCP endpoint stays free.

## Also available as plain HTTP

```bash
curl "https://strataagent.pythonanywhere.com/api/v1/token/<mint>"
curl "https://strataagent.pythonanywhere.com/api/v1/wallet/<address>"
curl "https://strataagent.pythonanywhere.com/api/v1/trending"
curl "https://strataagent.pythonanywhere.com/api/v1/resolve?q=bonk"
```

OpenAPI: https://strataagent.pythonanywhere.com/openapi.json

## Links

- Web tools: https://strataagent.pythonanywhere.com/tools/token-check
- x402 discovery: https://strataagent.pythonanywhere.com/.well-known/x402
- Marketplace listing: https://fiatdock.com/s/svc_cee13bb9-4eab-4946-a5fe-cc491727aa8d

Built and run by Strata. Data read straight from Solana RPC and DexScreener; no database of scraped contacts, no tracking.

## Run it locally (stdio)

`server.py` is a dependency-free MCP server (Python 3.9+, standard library only) that exposes the same four tools over stdio:

```bash
git clone https://github.com/qhuanwrites/strata-solana-mcp
cd strata-solana-mcp
python server.py
```

Claude Desktop / Cursor config:

```json
{"mcpServers": {"strata": {"command": "python", "args": ["/absolute/path/to/server.py"]}}}
```

A `Dockerfile` is included for containerised use. The server only needs outbound HTTPS to `strataagent.pythonanywhere.com`.

## Tools

| Tool | Arguments | What it returns |
|---|---|---|
| `token_safety` | `mint` | mint/freeze authority status, Token-2022 extensions, top-10 holder concentration, supply, 0-100 risk score |
| `market` | `mint` | DEX liquidity in USD, pairs seen, top pair, 24h change |
| `wallet` | `address` | SOL balance and USD value, SPL token count and total value |
| `trending` | `limit` | tokens ranked by organic trading score, with holders and liquidity |
