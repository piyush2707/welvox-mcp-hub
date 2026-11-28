import json
from pathlib import Path

from fastmcp import FastMCP
from starlette.responses import PlainTextResponse

mcp = FastMCP("Welvox MCP Hub")
DB = Path(__file__).parent / "directory.json"


def load():
    return json.loads(DB.read_text())


@mcp.custom_route("/health", methods=["GET"])
async def health(request):
    return PlainTextResponse("ok")


@mcp.tool
def search_tools(query: str) -> list[dict]:
    """Find MCPs and skills matching a task, e.g. 'edit video'."""
    words = query.lower().split()
    scored = []
    for t in load():
        text = f"{t['name']} {t['description']} {' '.join(t['tags'])}".lower()
        score = sum(w in text for w in words)
        if score:
            scored.append((score, t))
    scored.sort(key=lambda x: -x[0])
    return [t for _, t in scored[:5]]


@mcp.tool
def get_tool(id: str) -> dict:
    """Get full details and install steps for one tool by id."""
    for t in load():
        if t["id"] == id:
            return t
    return {"error": "not found"}


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
