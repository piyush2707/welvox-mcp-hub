# Welvox MCP Hub

A remote MCP server that helps AI tools find the right MCPs and skills for a task. Connect it once to Claude, ChatGPT, Cursor or any MCP-compatible client, then ask for a tool in plain words.

Built by [Welvox]

## What it does today

| Tool | What it does |
|------|--------------|
| `search_tools(query)` | Finds MCPs and skills that match a task, e.g. "browser testing" |
| `get_tool(id)` | Returns full details and the install link for one entry |

The directory lives in `directory.json`, so anyone can read it and suggest additions.

## Connect it

Add a custom connector in your AI tool and use this URL:

```
https://welvox-mcp-hub.onrender.com/mcp
```

In Claude: Settings → Connectors → Add custom connector.

Then try:
- "Find me a tool for browser testing"
- "I need to build an MCP server"
- "Get details for welvox-studio-ai"

The server runs on a free tier, so the first request after a quiet period can take a few seconds.

## Run it yourself

```bash
pip install -r requirements.txt
python server.py
```

The MCP endpoint is then at `http://localhost:8000/mcp`. Health check: `/health`.

To test locally, use [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Add a tool to the directory

Add an entry to `directory.json`:

```json
{
  "id": "short-unique-id",
  "name": "Tool name",
  "type": "mcp",
  "description": "One line on what it does",
  "tags": ["tag1", "tag2"],
  "install": "https://link-to-repo-or-install-steps"
}
```

Only submit tools you have checked yourself. Quality matters more than quantity.

## Roadmap

- [x] Phase 1: searchable directory (`search_tools`, `get_tool`)
- [ ] Phase 2: MCP generator, turning an API docs URL into a working MCP repo
- [ ] Phase 3: proxy to other MCP servers, with modules you can switch on or off
- [ ] Phase 4: accounts and saved setups
- [ ] Phase 5: community submissions and ratings

## Security

- Secrets are read from environment variables and never stored in the code.
- The docs fetcher used by the generator only allows http(s) URLs, blocks private and local addresses, and limits page size and request time.
