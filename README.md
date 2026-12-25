# Architecture Lab | Henrique Matias

**Solution Architecture · Microsoft Power Platform & Microsoft 365 · AI Engineering · Governance**

[Português](docs/README.pt-BR.md) | [LinkedIn](https://www.linkedin.com/in/ehnrique/) | [DEV Community](https://dev.to/henriquematias)

This repository is a portfolio of **reproducible, synthetic architecture exercises** prepared with AI assistance. It demonstrates engineering and governance decisions through executable examples, not client work, production results, or certifications.

## What is demonstrated?

| Case | Business problem | Engineering decision | Verified demo outcome |
|---|---|---|---|
| [01 — Power Platform governance](docs/01-governance.md) | Identify governance and operational risks without modifying the environment | Normalize an inventory, apply an explicit sample corporate policy, report exceptions and evidence gaps | Seven fictional resources; six findings across four resources: one critical, three high, two review |
| [02 — Agentic delivery gates](docs/02-agentic-delivery.md) | Prevent an AI-assisted change from breaking requirements or modifying acceptance tests | Isolate author, scope auditor and QA roles; preserve SHA-256 manifests; release only when all gates pass | Valid change accepted; regression rejected; test tampering rejected before execution |

**17 automated harness/unit tests passed** in the recorded local run. The valid and regression scenarios also ran six independent acceptance tests each; the tampering scenario intentionally did not execute its altered tests.

## Quick start

Python 3.10+; standard library only; no network, API keys, tenant, or paid service required.

From the repository root:

```bash
python -B -m unittest discover -v
python -B -m cases.governance.policy cases/governance/inventory.json
python -B -m cases.agentic.harness --scenario all
```

To regenerate the evidence files:

```bash
python -B -m cases.governance.policy cases/governance/inventory.json --output evidence/governance-report.json
python -B -m cases.agentic.harness --scenario all --output evidence/agentic-report.json
```

The `--scenario all` command succeeds only if all three release decisions match the stated expectations. A direct run of a rejected scenario returns exit code 1 intentionally.

## Architecture

```mermaid
flowchart LR
  I[Synthetic inventory] --> V[Schema validation]
  V --> P[Explicit policy]
  P --> F[Findings and evidence gaps]
  R[Protected requirements and baseline] --> A[Fixture author role]
  A --> G[Scope auditor]
  G -->|Pass| Q[Independent QA]
  G -->|Fail| X[Reject]
  Q -->|Pass + intact manifest| Y[Accept]
  Q -->|Fail or changed manifest| X
```

## Evidence

- [Local unit test output](evidence/unit-tests.txt)
- [Governance report (JSON)](evidence/governance-report.json)
- [Agentic delivery report (JSON)](evidence/agentic-report.json)
- [Run methodology and interpretation](docs/evidence.md)

## Boundaries

The governance input is fictitious and the rules are illustrative corporate controls, **not Microsoft compliance or licensing rules**. There is no connection to a real tenant. The orchestration case uses deterministic fixtures rather than live Claude, GPT or Gemini calls; it does not compare providers or claim model performance. The harness runs only known bundled Python candidates; it is not a sandbox for executing untrusted generated code.

No proprietary solutions, client information, credentials, or customer data are included. No financial or productivity impact is claimed.

## Related research

A retrospective documentary study of seven Power Platform applications examining the evolution of AI-assisted software engineering towards an agentic factory. Open-access preprint, not peer-reviewed.

Matias, H. (2026). *Da prática individual à fábrica agêntica: evolução de uma metodologia adaptativa de engenharia de software low-code assistida por inteligência artificial*. Preprint, Zenodo. https://doi.org/10.5281/zenodo.25618762
