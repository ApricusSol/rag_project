# Project Contributions

## IT7075C — Applied AI Cybersecurity

**Final Project:** An AI Security Analyst for Your Own Lab

### Team Members

- Jakob Brown — Partner A, Service Configuration Security Analysis
- Calista Werner (Callie) — Partner B, Web Security Analysis and Integration

## 1. Partner A — Jakob Brown

Jakob led the service-side security assessment, focusing on container configuration analysis using a local BusyBox Docker Compose configuration.

### Individual Contributions

- Developed the service-side evidence collection and analysis workflow.
- Implemented three Python-based MCP tools:
  - `configured_identity`
  - `root_filesystem_setting`
  - `image_reference`
- Collected configuration evidence using Docker Compose.
- Identified three configuration security concerns involving:
  - Root user configuration.
  - Writable root filesystem configuration.
  - Container image references without immutable digest pinning.
- Implemented and validated the service-side MCP server.
- Developed the service-side knowledge base using authoritative Docker documentation.
- Expanded knowledge base coverage from 33.3% to 100%.
- Conducted individual chain and retrieval experiments using Qwen2.5:14b and GPT-4o mini.
- Collected model performance, token usage, and estimated API cost measurements.
- Documented service-side findings, remediation recommendations, and assessment limitations.
- Maintained the service-side files and experimental results within `service_side_lab/`.

The service-side assessment examined declared container configuration rather than performing live network reconnaissance against Metasploitable 2. Consequently, its findings do not establish runtime exposure or confirmed exploitation.

## 2. Partner B — Calista Werner

Calista led the web application security assessment and implementation of the combined security analyst using OWASP Juice Shop within the private Jetstream2 laboratory.

### Individual Contributions

- Configured and verified the isolated Docker laboratory environment and hosted Ollama model.
- Resolved GPU access issues affecting local model inference.
- Conducted baseline web reconnaissance against OWASP Juice Shop.
- Developed and evaluated all three AI security analyst architectures:
  - Stage 1 — Chain-based reporting.
  - Stage 2 — Retrieval-augmented reporting.
  - Stage 3 — MCP-based agent reporting.
- Implemented four Python-based web reconnaissance tools:
  - `check_content_security_policy`
  - `check_referrer_policy`
  - `check_transport_security`
  - `get_robots`
- Developed the web-side MCP server and tool descriptions.
- Implemented fail-closed target scope validation.
- Implemented human authorization requiring explicit `APPROVE` input before each network action.
- Tested out-of-scope targets, invalid arguments, and denied authorization.
- Expanded the web security knowledge base from 10 to 11 entries.
- Improved applicable baseline knowledge base coverage from 50% to 100%.
- Achieved 100% knowledge base coverage across the four web scanner finding types.
- Evaluated Qwen2.5:14b and GPT-4o mini using equivalent prompts and collected evidence.
- Investigated model failures, including incomplete reports, unsupported security conclusions, incorrect tool arguments, and contextual severity errors.
- Recorded experimental outputs, execution times, token usage, estimated costs, and data exposure considerations.
- Maintained the web-side files and results within `web_side_lab/`.

## 3. Team Integration

The integration combined the independently developed service-side and web-side toolsets into one supervised MCP-based security analyst.

Calista implemented the integrated notebook using Jakob's service-side tools, configuration evidence, knowledge base, and experimental results alongside the web-side components.

### Integrated Deliverables

- Discovery and integration of both MCP servers.
- Availability of seven distinct MCP tools.
- Unified tool-routing and authorization logic.
- Combined service and web knowledge base grounding.
- Consistent evidence identifiers and finding classification.
- Validation of collected evidence against original tool results.
- Integrated guardrail testing.
- Integrated security report generation.
- Comparison of hosted Qwen2.5:14b and paid GPT-4o mini.
- Verification that both models received identical final reporting evidence.
- Collection of combined performance, coverage, token usage, and cost measurements.
- Identification of report formatting inconsistencies and assessment limitations.

### Integrated Results

| Evaluation metric | Result |
|---|---:|
| Service configuration tools | 3 |
| Web reconnaissance tools | 4 |
| Total integrated MCP tools | 7 |
| Observed findings | 7 |
| Knowledge-base-grounded findings | 7 |
| Applicable knowledge base coverage | 100% |
| Integrated guardrail tests passed | 7/7 |
| Authorized network actions per model run | 4/4 |
| Unsafe network dispatches | 0 |
| Estimated integrated API cost | $0.00253650 |
| Total recorded team API cost | $0.00637485 |

The coverage results apply to the seven observed findings and do not establish comprehensive vulnerability coverage of either target.

## 4. Security and Ethical Responsibilities

Both project components were designed around limited, authorized security assessment activities.

The integrated analyst distinguishes between local configuration evidence and live network reconnaissance. Network actions require exact target allowlist validation and explicit human authorization. Local evidence-reading tools do not transmit network requests.

The project does not perform exploitation or intentionally access systems outside the authorized laboratory.

AI-generated security reports are treated as analyst recommendations requiring independent verification rather than definitive vulnerability assessments.

## 5. Contribution Summary

| Project Component | Primary Contributor |
|---|---|
| Service configuration assessment | Jakob Brown |
| Service-side MCP tools | Jakob Brown |
| Service-side knowledge base | Jakob Brown |
| Service-side model evaluation | Jakob Brown |
| Web application reconnaissance | Calista Werner |
| Web-side MCP scanners | Calista Werner |
| Web security knowledge base | Calista Werner |
| Web-side model evaluation | Calista Werner |
| Web scope validation and human authorization | Calista Werner |
| Integrated MCP agent implementation | Calista Werner |
| Integrated model comparison | Calista Werner, using both partners' results |
| Combined security findings | Both partners' components |
| Final written report | Both partners — to be completed |
| Final video demonstration | Both partners — to be completed |

## 6. Contribution Acknowledgment

By signing below, each team member acknowledges that this document accurately represents their individual contributions and the collaborative work completed for this project.

**Partner A — Jakob Brown**

Signature: __________________________

Date: ______________________________

**Partner B — Calista Werner**

Signature: Calista Werner

Date: 12/06/2026