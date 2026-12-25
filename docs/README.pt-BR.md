# Architecture Lab | Henrique Matias

**Arquitetura de soluções · Microsoft Power Platform e Microsoft 365 · Engenharia de software com IA · Governança**

[English](../README.md) | [LinkedIn](https://www.linkedin.com/in/ehnrique/) | [DEV Community](https://dev.to/henriquematias)

Portfólio de exercícios técnicos independentes, com dados fictícios e preparados com assistência de IA. O objetivo é demonstrar decisões de arquitetura, qualidade e governança com código executável e evidências, sem alegar implantação em empresas ou resultados de produção.

## Casos

| Caso | O que demonstra | Resultado observado |
|---|---|---|
| [01 — Governança Power Platform](01-governance.md) | Avaliação de inventário segundo política corporativa demonstrativa, separando falhas e lacunas de evidência | 7 recursos fictícios, 6 achados em 4 recursos: 1 crítico, 3 altos, 2 para revisão |
| [02 — Esteira de engenharia multiagente](02-agentic-delivery.md) | Separação entre autor, auditor de escopo e testes; preservação da baseline e regras aprovadas | Alteração correta aceita; regressão rejeitada; adulteração de testes bloqueada antes da execução |

**17 testes automatizados aprovados** na execução local registrada. O caso multiagente executa adicionalmente seis testes de aceitação por cenário que ultrapassa a barreira de escopo.

## Reproduzir

Requer Python 3.10+ e a biblioteca padrão. Sem conectores, APIs, licenças ou tenant.

```bash
python -B -m unittest discover -v
python -B -m cases.governance.policy cases/governance/inventory.json
python -B -m cases.agentic.harness --scenario all
```

Os resultados estão em [evidence](../evidence/). O [relatório metodológico](evidence.md) explica o que é evidência e o que ainda não foi avaliado.

## Limites

O inventário é sintético; as políticas não são regras universais de licenciamento e segurança da Microsoft. A esteira usa candidatos/fixtures determinísticos, não chama Claude, GPT ou Gemini e não é um benchmark entre modelos. O executor não é isolamento seguro para código arbitrário. Nenhum código de cliente, dados corporativos, credencial ou alegação de ROI foi incluído.

## Publicação científica relacionada

Estudo documental retrospectivo de sete aplicações Power Platform, sobre a evolução da engenharia de software assistida por IA para uma fábrica de agentes. Preprint de acesso aberto, ainda não revisado por pares.

Matias, H. (2026). *Da prática individual à fábrica agêntica: evolução de uma metodologia adaptativa de engenharia de software low-code assistida por inteligência artificial*. Preprint, Zenodo. https://doi.org/10.5281/zenodo.25618762
