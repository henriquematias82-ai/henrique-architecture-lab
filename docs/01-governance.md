# Case 01 | Offline Power Platform governance assessment

## Design decision

A governance report should distinguish observed inventory metadata, policy exceptions and unknowns. A failed connection is a reason to investigate an enabled resource; it is not evidence that a particular flow run failed. A disabled flow with a failed connection is a review item, not automatically an active incident.

This sample works offline. Its JSON schema is a deliberately simplified normalized export, not a Microsoft API schema. Production integration would require validated tenant permissions, current creator versus owner and connection-identity evidence, run history, snapshot coverage, rollout constraints and an approved corporate policy.

## Example policy

| Rule | Severity | Condition |
|---|---|---|
| ALM-01 | High | Unmanaged solution state for a resource in HOMO or PROD |
| EVID-01 | Review | Unknown solution state in HOMO or PROD |
| SHARE-01 | High | DEV resource shared with everyone |
| EVID-02 | Review | Unknown DEV sharing |
| OWN-01 | High | PROD flow with individual owner in sample input |
| EVID-03 | Review | Unknown PROD flow owner |
| CONN-01 | Critical | Enabled resource with connection state error |
| EVID-04 | Review | Enabled resource with unknown connection state |
| CONN-02 | Review | Disabled resource with connection state error |

The term "critical" is a sample prioritization label, not a real-world incident declaration. No rule automatically performs remediation.

## Recorded fixture results

| Resource | Findings |
|---|---|
| APP-DEMO-001 | No finding (positive control) |
| APP-DEMO-002 | SHARE-01 |
| FLOW-DEMO-003 | ALM-01, OWN-01, CONN-01 |
| FLOW-DEMO-004 | EVID-04 |
| FLOW-DEMO-005 | CONN-02 |
| APP-DEMO-006 | No finding |
| FLOW-DEMO-007 | No finding |

See [inventory.json](../cases/governance/inventory.json), [policy.py](../cases/governance/policy.py) and [actual JSON report](../evidence/governance-report.json).

## Verification

Tests assert exact findings, reject duplicate resource IDs, invalid environments, missing fields and string-valued booleans, separate unknown from healthy, check no input mutation, and prove deterministic results under input reorder. A production tool would additionally require schema versions, real identity and permissions joins, pagination handling, coverage metrics, error and retry logs, and approval before actions.

## Português

O caso demonstra diagnóstico de governança a partir de um inventário fictício, com política corporativa explícita. A saída recomenda investigação e não executa mudanças. Campos desconhecidos não são tratados como saudáveis. Uma conexão em erro não comprova uma execução de fluxo com falha. A integração com o ambiente real demandaria autorização e evidências adicionais.
