"""
Partner B — Web Security Reconnaissance MCP Server.

Read-only reconnaissance of the authorized OWASP Juice Shop
container. No exploitation or destructive actions.
"""

import http.client
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from web_scope import (
    WEB_PORT,
    require_web_target
)


mcp = FastMCP(
    "web-recon",
    log_level="WARNING"
)

KB_PATH = Path(__file__).with_name(
    "web_security_kb.md"
)

REQUEST_TIMEOUT = 8

def _http_get(target: str, path: str = "/"):
    """
    Make one ordinary HTTP GET request to the authorized
    lab target on its fixed web application port.

    No proxy, DNS hostname resolution, or automatic
    redirect following is used.
    """

    require_web_target(target)

    connection = http.client.HTTPConnection(
        target,
        WEB_PORT,
        timeout=REQUEST_TIMEOUT
    )

    try:

        connection.request(
            "GET",
            path,
            headers={
                "User-Agent": "IT7075-Web-Recon/1.0"
            }
        )

        response = connection.getresponse()

        headers = {
            name.lower(): value
            for name, value in response.getheaders()
        }

        body = response.read(4096)

        return {
            "status": response.status,
            "headers": headers,
            "body": body.decode(
                "utf-8",
                errors="replace"
            )
        }

    finally:

        connection.close()

@mcp.tool()
def check_content_security_policy(target: str) -> dict:
    """
    Examine the Content-Security-Policy response header
    on the authorized Juice Shop homepage.

    Reports whether the header is present or missing.
    Does not test or confirm cross-site scripting.
    """

    require_web_target(target)

    try:

        response = _http_get(target)

    except (OSError, http.client.HTTPException) as error:

        return {
            "tool": "check_content_security_policy",
            "status": "error",
            "error": str(error),
            "findings": []
        }

    if not 200 <= response["status"] < 300:

        return {
            "tool": "check_content_security_policy",
            "status": "inconclusive",
            "http_status": response["status"],
            "findings": []
        }

    csp = response["headers"].get(
        "content-security-policy"
    )

    findings = []

    if csp is None:

        findings.append({
            "type": "missing_csp",
            "observation": (
                "Content-Security-Policy header missing "
                "from the observed homepage response."
            ),
            "evidence": {
                "header": "Content-Security-Policy",
                "present": False
            },
            "limitation": (
                "Missing header does not establish "
                "an exploitable XSS vulnerability or "
                "the absence of a CSP meta element."
            )
        })

    return {
        "tool": "check_content_security_policy",
        "target": target,
        "status": "success",
        "http_status": response["status"],
        "header_value": csp,
        "findings": findings
    }

@mcp.tool()
def check_referrer_policy(target: str) -> dict:
    """
    Examine the Referrer-Policy response header on the
    authorized Juice Shop homepage.

    Reports a missing explicit header without claiming
    that sensitive referrer information was leaked.
    """

    require_web_target(target)

    try:

        response = _http_get(target)

    except (OSError, http.client.HTTPException) as error:

        return {
            "tool": "check_referrer_policy",
            "status": "error",
            "error": str(error),
            "findings": []
        }

    if not 200 <= response["status"] < 300:

        return {
            "tool": "check_referrer_policy",
            "status": "inconclusive",
            "http_status": response["status"],
            "findings": []
        }

    policy = response["headers"].get(
        "referrer-policy"
    )

    findings = []

    if policy is None:

        findings.append({
            "type": "missing_referrer_policy",
            "observation": (
                "Referrer-Policy header missing from "
                "the observed homepage response."
            ),
            "evidence": {
                "header": "Referrer-Policy",
                "present": False
            },
            "limitation": (
                "Browser defaults or HTML-level policies "
                "may still restrict referrer information."
            )
        })

    return {
        "tool": "check_referrer_policy",
        "target": target,
        "status": "success",
        "http_status": response["status"],
        "header_value": policy,
        "findings": findings
    }

@mcp.tool()
def check_transport_security(target: str) -> dict:
    """
    Check whether the authorized Juice Shop application
    responds successfully over cleartext HTTP.

    Records HSTS header presence as contextual evidence.
    Does not claim HTTPS is unavailable or perform
    TLS downgrade attacks.
    """

    require_web_target(target)

    try:

        response = _http_get(target)

    except (OSError, http.client.HTTPException) as error:

        return {
            "tool": "check_transport_security",
            "status": "error",
            "error": str(error),
            "findings": []
        }

    if not 200 <= response["status"] < 300:

        return {
            "tool": "check_transport_security",
            "status": "inconclusive",
            "http_status": response["status"],
            "findings": []
        }

    hsts = response["headers"].get(
        "strict-transport-security"
    )

    findings = [
        {
            "type": "cleartext_http",
            "observation": (
                "The application returned a successful "
                "response over cleartext HTTP."
            ),
            "evidence": {
                "protocol": "HTTP",
                "port": WEB_PORT,
                "http_status": response["status"]
            },
            "limitation": (
                "This observation does not establish that "
                "sensitive data was transmitted or that "
                "HTTPS is unavailable elsewhere."
            )
        }
    ]

    return {
        "tool": "check_transport_security",
        "target": target,
        "status": "success",
        "http_status": response["status"],
        "hsts_header_present": hsts is not None,
        "hsts_header_value": hsts,
        "hsts_limitation": (
            "HSTS applicability cannot be established "
            "from an insecure HTTP response accessed "
            "through an IP address."
        ),
        "findings": findings
    }

@mcp.tool()
def get_robots(target: str) -> dict:
    """
    Retrieve the public robots.txt file from the authorized
    Juice Shop application.

    Reports explicitly listed Disallow directives.
    Does not visit the listed paths or establish that
    any listed resources are sensitive or accessible.
    """

    require_web_target(target)

    try:

        response = _http_get(
            target,
            path="/robots.txt"
        )

    except (OSError, http.client.HTTPException) as error:

        return {
            "tool": "get_robots",
            "status": "error",
            "error": str(error),
            "findings": []
        }

    content_type = response["headers"].get(
        "content-type",
        ""
    )

    findings = []

    if (
        response["status"] == 200
        and content_type.lower().startswith("text/plain")
    ):

        directives = [
            line.strip()
            for line in response["body"].splitlines()
            if line.strip().lower().startswith("disallow:")
        ]

        if directives:

            findings.append({
                "type": "robots_directives",
                "observation": (
                    "The public robots.txt response "
                    "contains Disallow directives."
                ),
                "evidence": directives,
                "limitation": (
                    "Disallow directives are not access "
                    "controls and do not establish "
                    "unauthorized resource exposure."
                )
            })

        status = "success"

    else:

        status = "inconclusive"

    return {
        "tool": "get_robots",
        "target": target,
        "status": status,
        "http_status": response["status"],
        "content_type": content_type,
        "response_sample": response["body"],
        "sample_limit_bytes": 4096,
        "findings": findings
    }


@mcp.resource("kb://websec")
def websec_kb() -> str:
    """
    Return the local web security knowledge base.
    This operation does not contact a network target.
    """

    return KB_PATH.read_text(
        encoding="utf-8"
    )

if __name__ == "__main__":
    mcp.run()
    