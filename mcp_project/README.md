# MCP Server Development and Security Audit

## Project Overview

This project implements and evaluates a Model Context Protocol (MCP) server designed for simulated cybersecurity reconnaissance and vulnerability analysis. The server exposes tools for simulated port scanning, CVE knowledge-base lookups, and host exposure summaries. It uses a local CVE knowledge base to evaluate how accurately vulnerability information is returned to an MCP client.

The project compares an original keyword-based CVE lookup tool against an improved version-aware implementation. It also evaluates the effects of incomplete and deliberately vague knowledge-base entries on the reliability of tool responses.

## Environment

- Python 3.12
- MCP Python SDK 1.x
- Visual Studio Code
- Jupyter Notebook
- Local simulated hosts and CVE knowledge base

## Custom Implementation

The server includes a simulated host at `10.0.0.30` exposing SSH, HTTP, and Redis services.

The custom `summarize_host_exposure()` tool reports open ports, service banners, and potential security configuration concerns without performing actual network scanning.

## Running the Project

1. Create and activate a Python virtual environment.
2. Install the MCP SDK and Jupyter dependencies.
3. Open `mcp_notebook.ipynb` using the project's Python environment.
4. Execute the notebook cells in the documented order.
5. Review `results_mine.csv` for the baseline and intentionally vague knowledge-base measurements.

## Security Considerations

All simulated scans operate offline and do not send network traffic. Results reflect the local knowledge base and are not proof of vulnerability or exploitability.

The experiment demonstrates how incomplete or imprecise knowledge can produce misleading results even when the underlying MCP tools operate as designed.