"""Read only the three checks from a saved service configuration evidence file."""

from typing import TypedDict

from mcp.server.fastmcp import FastMCP

from evidence import read_snapshot

mcp = FastMCP("local-service-evidence")


class Finding(TypedDict):
    id: str
    field: str
    value: str | bool | None
    status: str


def check(check_id: str) -> Finding:
    snapshot = read_snapshot()
    return next(row for row in snapshot["checks"] if row["id"] == check_id)


@mcp.tool()
def configured_identity() -> Finding:
    """Read the explicitly configured container user and its assessed identity status."""
    return check("UID")


@mcp.tool()
def root_filesystem_setting() -> Finding:
    """Read the configured root-filesystem write policy and its assessed status."""
    return check("FILESYSTEM")


@mcp.tool()
def image_reference() -> Finding:
    """Read the image reference and whether it includes an immutable SHA-256 digest."""
    return check("IMAGE")


if __name__ == "__main__":
    mcp.run(transport="stdio")
