# AI Security Analyst - Final Capstone

IT7075C - Applied AI in Cybersecurity

## Team Members

- Jakob Brown - Partner A
- Calista Werner - Partner B

## Project Overview

This project implements a supervised AI security analyst
using chain-based reporting, retrieval-augmented generation,
and MCP-enabled autonomous tool selection.

The combined implementation evaluates saved local Docker
Compose configuration evidence and performs authorized
web reconnaissance against OWASP Juice Shop.

## Project Structure

- service_side_lab/
  Local service configuration evidence, MCP tools,
  knowledge base, and individual model evaluation.

- web_side_lab/
  Live web reconnaissance, MCP scanners, scope validation,
  knowledge base, individual agent, and model evaluation.

- team_integration/
  Integrated MCP security analyst, authorization controls,
  evidence normalization, combined reports, and comparison
  results.

## Models

- Qwen2.5:14b hosted through Ollama
- GPT-4o-mini accessed through the OpenAI API

## Security Controls

- Exact web target allowlist
- Fixed authorized application port
- Independent scanner-level scope validation
- Tool-specific argument validation
- Individual human approval for every network action
- Read-only local configuration evidence tools
- Bounded agent execution
- Evidence and knowledge base verification
- Source attribution
- Post-execution report auditing

## Results

- Seven integrated MCP tools
- Seven reproduced baseline observations
- Seven out of seven integrated guardrail tests passed
- 100% applicable knowledge base coverage
- Zero unauthorized network dispatches in recorded runs
- Both models completed all seven available tools
- Identical final reporting inputs verified
- Estimated recorded team API expenditure: $0.00637485

## Limitations

The service-side implementation examines declared
Docker Compose configuration rather than live
Metasploitable service exposure.

The web-side implementation performs a limited set
of non-exploitative HTTP reconnaissance checks.

The results do not establish comprehensive vulnerability
coverage or successful exploitation.

AI-generated findings require independent human review.

## Reproduction

Follow the original course lab setup instructions.

Install the dependencies using requirements.txt and
activate the project virtual environment.

Use the individual notebooks for independent assessments
and team_integration/integrated_security_analyst.ipynb
for the combined assessment.

Configure API credentials locally in .env.

Never commit API credentials or expose the vulnerable
lab targets to external networks.