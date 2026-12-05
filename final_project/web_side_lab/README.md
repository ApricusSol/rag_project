# Partner B - Web Security Analysis

**Author:** Calista Werner

**Target:** OWASP Juice Shop

**Authorized address:** 172.30.0.20

**Authorized port:** 3000

## Overview

This project implements an AI-assisted web security
analyst using chain-based reporting, retrieval-augmented
generation, and supervised MCP reconnaissance.

## Models

- Hosted: Qwen2.5:14b through Ollama
- Paid API: GPT-4o-mini

## Scanning Toolkit

- check_content_security_policy
- check_referrer_policy
- check_transport_security
- get_robots

All scanners perform reconnaissance only.
No exploitation is performed.

## Security Controls

- Exact-address target allowlist
- Fixed scanner ports
- Independent server-side scope validation
- Individual human approval before network-tool dispatch
- Bounded agent iterations
- Evidence-based knowledge base grounding

## Files

- partner_b_web_analysis.ipynb:
  Complete implementation and experimental results.

- recon_server_web.py:
  MCP web reconnaissance server.

- web_scope.py:
  Web-side scope enforcement.

- web_security_kb.md:
  Expanded web security knowledge base.

- SOURCES.md:
  Authoritative security references.

- results/:
  Raw observations, reports, audit logs, metrics,
  and comparison results.

## Results

- Four successfully implemented reconnaissance tools
- 10/10 initial scope validation tests passed
- 4/4 scanner refusal tests passed
- Knowledge base expanded from 10 to 11 entries
- Applicable retrieval coverage increased from 50% to 100%
- Both models completed all four MCP scanners
- Both controlled reports achieved 24/24 points under
  the finding-level evaluation rubric
- No unauthorized MCP dispatches

## Safety

This project is intended exclusively for the authorized
private course laboratory.

Do not scan external systems, publish vulnerable target
ports, or remove the scope and approval requirements.

API credentials must be maintained outside the repository.
