# Evidence and interpretation | Evidências e interpretação

The evidence files were produced by executing the commands in the root README on the bundled source and fixtures. The Python version and code hashes are recorded in `evidence/source-manifest.json`. They establish reproducibility and what ran locally, not deployment, business value or Microsoft service behavior.

- `unit-tests.txt`: real console output of Python's unittest discovery, including 17 passed tests.
- `governance-report.json`: actual evaluation of seven sample records, including the inventory hash, all six findings and explicit limitations.
- `agentic-report.json`: execution results across three deterministic scenarios, with acceptance outputs, SHA-256 manifests and release decisions.
- `source-manifest.json`: hashes of distributed source, fixtures and docs (not evidence files, which contain variable elapsed times).

The acceptance suite is separate from the 17 harness/validation tests. Expected negative tests count as successful **only when the system actually rejects the bad candidate**. Elapsed times in logs are incidental to this environment and must not be interpreted as performance benchmarks.

## Português

As evidências foram geradas por execução local, não por estimativa. Os testes negativos só são considerados aprovados se a esteira rejeitar efetivamente a alteração incorreta. Hashes confirmam os arquivos avaliados, não a qualidade de um modelo. Não houve acesso a tenant, validação em homologação ou comparação de Claude, GPT e Gemini. O próximo passo, se desejado, seria avaliar adaptadores reais com credenciais controladas, testes externos e custos registrados por alteração aceita.
