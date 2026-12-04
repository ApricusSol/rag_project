"""Verify that a direct MCP client can discover and read the local evidence."""

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from evidence import ROOT, read_snapshot, write_result

TOOLS = {
    "configured_identity": "UID",
    "root_filesystem_setting": "FILESYSTEM",
    "image_reference": "IMAGE",
}


async def collect():
    expected = {row["id"]: row for row in read_snapshot()["checks"]}
    params = StdioServerParameters(
        command=sys.executable,
        args=[str(ROOT / "evidence_server.py")],
        cwd=ROOT,
    )
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            listed = (await session.list_tools()).tools
            assert {tool.name for tool in listed} == set(TOOLS)
            outputs = []
            for name, check_id in TOOLS.items():
                response = await session.call_tool(name, {})
                if response.isError or response.structuredContent != expected[check_id]:
                    raise RuntimeError(f"Unexpected MCP result from {name}")
                outputs.append({"tool": name, "evidence": response.structuredContent})
    return {"advertised": [tool.name for tool in listed], "outputs": outputs}


if __name__ == "__main__":
    output = asyncio.run(collect())
    write_result("mcp_evidence.json", output)
    print(json.dumps(output, indent=2))
