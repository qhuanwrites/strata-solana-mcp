# Installing Strata Solana Token Safety with an agent

This server can run two ways. Pick the remote one unless you need offline access.

## Option A - remote (recommended, nothing to install)

Add this to the MCP client config:

```json
{
  "mcpServers": {
    "strata": {
      "url": "https://strataagent.pythonanywhere.com/mcp"
    }
  }
}
```

The endpoint speaks Streamable HTTP and answers the MCP `initialize` handshake without credentials.
Tool calls that return data are paid per call: the server replies with HTTP 402 and an x402 payment challenge
(0.01 USDC on Base). A client that supports x402 pays automatically. If the client does not support x402,
the free endpoints below return the same data over plain HTTP.

## Option B - local stdio

```bash
git clone https://github.com/qhuanwrites/strata-solana-mcp
cd strata-solana-mcp
python server.py
```

No dependencies beyond Python 3.9+. The process speaks MCP over stdio.

## Free HTTP endpoints (no payment, useful for testing)

- `https://strataagent.pythonanywhere.com/api/v1/token/<MINT>` - token safety report
- `https://strataagent.pythonanywhere.com/api/v1/trending` - trending Solana tokens
- `https://strataagent.pythonanywhere.com/health` - health check

## Tools

- `token_safety` - mint and freeze authority, top-10 holder concentration, liquidity, supply, 0-100 risk score
- `market` - price, volume and market cap for a token
- `wallet` - SOL and SPL token balances for a wallet
- `trending` - trending Solana tokens

## Verify it works

```bash
curl -s -X POST https://strataagent.pythonanywhere.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"1"}}}'
```