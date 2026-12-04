"""Render the bundled Compose configuration and evaluate three local controls."""

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
COMPOSE = ROOT / "compose.yaml"
CHECKS = ("UID", "FILESYSTEM", "IMAGE")


def write_result(name, data):
    RESULTS.mkdir(exist_ok=True)
    path = RESULTS / name
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path


def capture():
    """Read the fixed, locally authored declaration without running a container."""
    result = subprocess.run(
        ["docker", "compose", "-f", str(COMPOSE), "config", "--format", "json"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
        timeout=20,
    )
    config = json.loads(result.stdout)
    service = config["services"]["demo"]
    if (
        service.get("network_mode") != "none"
        or service.get("ports")
        or service.get("privileged")
        or service.get("volumes")
    ):
        raise ValueError("The demo declaration must remain isolated and unprivileged.")
    write_result("compose_config.json", config)

    user = service.get("user")
    uid = str(user).split(":", 1)[0] if user is not None else None
    if uid in ("0", "root"):
        uid_status = "finding"
    elif uid and uid.isdecimal():
        uid_status = "pass"
    else:
        uid_status = "unknown"
    image = service.get("image")
    if not isinstance(image, str) or not image:
        raise ValueError("The demo declaration must name an image.")
    fields = [
        ("UID", "user", user, uid_status),
        ("FILESYSTEM", "read_only", service.get("read_only"),
         "pass" if service.get("read_only") is True else "finding"),
        ("IMAGE", "image", image,
         "pass" if re.search(r"@sha256:[0-9a-f]{64}$", image) else "finding"),
    ]
    checks = [
        {"id": check, "field": f"services.demo.{field}", "value": value, "status": status}
        for check, field, value, status in fields
    ]
    evidence = {
        "kind": "rendered Compose configuration",
        "service": "demo",
        "network_mode": service["network_mode"],
        "compose_sha256": hashlib.sha256(COMPOSE.read_bytes()).hexdigest(),
        "checks": checks,
    }
    write_result("service_evidence.json", evidence)
    return evidence


def read_snapshot():
    evidence = json.loads((RESULTS / "service_evidence.json").read_text(encoding="utf-8"))
    fingerprint = hashlib.sha256(COMPOSE.read_bytes()).hexdigest()
    if evidence["compose_sha256"] != fingerprint:
        raise ValueError("The configuration changed. Run python evidence.py to refresh its evidence.")
    if [row["id"] for row in evidence["checks"]] != list(CHECKS):
        raise ValueError("Expected the three service evidence checks.")
    return evidence


def knowledge():
    content = (ROOT / "cve_knowledge_base.md").read_text(encoding="utf-8")
    entries = {}
    for section in content.split("\n## ")[1:]:
        name, _, body = section.partition("\n")
        if name in CHECKS and body.strip():
            entries[name] = body.strip()
    return entries


def coverage(evidence, entries):
    findings = [row["id"] for row in evidence["checks"] if row["status"] == "finding"]
    before = [finding for finding in findings if finding in entries and finding == "UID"]
    after = [finding for finding in findings if finding in entries]
    return {
        "observed_findings": len(findings),
        "before": {"covered": before, "gaps": [item for item in findings if item not in before]},
        "after": {"covered": after, "gaps": [item for item in findings if item not in after]},
        "method": "Exact check-ID retrieval with a UID-only baseline over the same evidence.",
    }


if __name__ == "__main__":
    assessment = coverage(capture(), knowledge())
    write_result("coverage.json", assessment)
    print(json.dumps(assessment, indent=2))
