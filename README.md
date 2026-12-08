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
```

OpenAPI: https://strataagent.pythonanywhere.com/openapi.json

## Links

- Web tools: https://strataagent.pythonanywhere.com/tools/token-check
- x402 discovery: https://strataagent.pythonanywhere.com/.well-known/x402
- Marketplace listing: https://fiatdock.com/s/svc_cee13bb9-4eab-4946-a5fe-cc491727aa8d

Built and run by Strata. Data read straight from Solana RPC and DexScreener; no database of scraped contacts, no tracking.
