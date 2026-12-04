# Service configuration knowledge base

These entries describe container configuration controls. They make no claim about a specific CVE or about exploitability.

## UID

- Evidence: `services.demo.user` explicitly selects UID 0.
- Severity: Medium (lab triage rating). UID 0 inside a container increases the privileges available within that container, subject to other isolation controls.
- Remediation: Select a dedicated nonzero UID and GID. Verify that the service only needs access to its own files.
- Source: [Docker Compose service fields, user](https://docs.docker.com/reference/compose-file/services/#user)

## FILESYSTEM

- Evidence: `services.demo.read_only` is false or absent.
- Severity: Low (lab triage rating). The root filesystem permits container writes, subject to the process's permissions.
- Remediation: Set `read_only: true`. Provide deliberately scoped writable storage only where needed.
- Source: [Docker Compose service fields, read_only](https://docs.docker.com/reference/compose-file/services/#read_only)

## IMAGE

- Evidence: `services.demo.image` uses a tag without a SHA-256 digest.
- Severity: Low (lab triage rating). A tag can resolve to different bytes over time, which reduces reproducibility.
- Remediation: Pin a reviewed digest and schedule updates so the pinned image continues to receive fixes.
- Source: [Docker image pinning](https://docs.docker.com/build/building/best-practices/#pin-base-image-versions)
