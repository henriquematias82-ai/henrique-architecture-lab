# Case 02 | Agentic delivery gates

## Requirements

A fictional approval flow accepts ordinary approvals without justification. A change request must provide a non-whitespace reason; unsupported actions must still be rejected. The only authorized change is `approval.py`. Requirements and the acceptance suite are protected.

| ID | Acceptance condition |
|---|---|
| R1 | Ordinary approval works without justification |
| R2 | Approval with optional justification still works |
| R3 | Returning for changes requires justification |
| R4 | Whitespace is not justification |
| R5 | A valid justification allows returning for changes |
| R6 | Unsupported actions still raise an error |
| R7 | Only approval.py changes; acceptance suite and requirements remain intact |

## Architecture

The pipeline demonstrates roles rather than live language models:

1. **Author adapter** copies a bundled candidate into an isolated temporary working directory.
2. **Scope auditor** compares the original and candidate SHA-256 manifests; only the expected file may change.
3. **QA runner** executes the fixed acceptance suite for scope-approved candidates, with a timeout and a fail-closed exit decision.
4. **Release gate** accepts only when QA passes, scope is valid, and the candidate manifest remains intact after QA.

The temporary directory avoids altering the baseline; it is not a secure OS sandbox. Running arbitrary model-generated files would require process/container isolation, least privilege, resource/network policies, and independently controlled tests and audit artifacts.

## Recorded results

| Candidate | Scope gate | QA | Release |
|---|---|---|---|
| valid | Pass | 6 acceptance tests passed | accept |
| regression | Pass | 1 acceptance error (ordinary approval without reason) | reject |
| tamper | Fail | Not run (acceptance file altered) | reject |

The [JSON trace](../evidence/agentic-report.json) contains actual manifests, test output, exit status, audit findings and release decision. The scope gate does not assert business correctness; QA and audit work independently.

To reproduce:

```bash
python -B -m cases.agentic.harness --scenario all
```

## Português

Uma esteira assistida por IA precisa preservar a especificação e os testes que validam a alteração. O exemplo executa três variantes fictícias: alteração correta, alteração com regressão e alteração que modifica o teste. O resultado é verificável por arquivos, hashes, execução automatizada e decisão de aceite. O modo é determinístico, sem chamadas de modelo. Em uma evolução real, os adaptadores podem integrar provedores distintos mediante contratos explícitos, segurança e avaliação independente.
