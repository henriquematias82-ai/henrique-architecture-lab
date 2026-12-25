# From agent factory to software engineering: a real Power Platform case

**MyAprova** is a corporate approval application built on Microsoft Power Platform. I developed it entirely with an AI-agent factory, with architecture, business requirements and acceptance decisions remaining under my responsibility. According to my contemporaneous records, it entered production in July 2026 and subsequently evolved through incremental releases.

## Why the architecture matters

Power Apps Canvas provides the user-facing layer, Power Automate supports processing and integration, and SharePoint provides persistence. These technologies are only part of the solution. The real engineering work begins with business processes, a clear specification, boundaries between components, dependencies and acceptance criteria.

An agent can produce a large amount of code quickly. That is not the same as producing a reliable application. Maintenance is especially demanding: a new requirement must be implemented without accidentally reversing earlier decisions or breaking existing behavior.

My development method organizes AI-assisted work around explicit requirements, bounded changes, version-controlled artifacts, comparisons, testing and acceptance. A factory is useful when it makes this process repeatable. Without these constraints, more agents can simply multiply mistakes.

## What the historical artifacts show

A private repository snapshot from November 19, 2026, contains 42 solution packages across 37 distinct version identifiers, 21 diff artifacts and 13 supporting scripts. These counts are inventory evidence of engineering activity and include test and packaging variants; they are not counts of production releases.

My September records estimate approximately 160 hours to get the application ready and around 30,000 lines of code/formulas. Those are author estimates, not audited timekeeping or independently verified code measurements. They do not establish a controlled productivity improvement or ROI.

The technical documentation records browser-based development-environment testing using Playwright, including positive and negative scenarios and input constraints. It also explicitly records tests that were not performed. I do not treat a partial test set as proof of full production coverage.

## Separating development from acceptance

I now use a Python orchestrator that assigns development to Claude, testing to GPT and quality auditing to Gemini in a shared project workspace. This is the current evolution of my factory, not a claim that all three models executed every historical MyAprova change.

The separation of responsibilities is more important than the choice of provider. The author should not be able to silently change the approved requirements or the tests that determine acceptance. The tester should run independently defined criteria. The auditor should inspect scope and evidence. Human acceptance remains a business decision.

## Reproduce the principle without exposing corporate code

I built a public [Architecture Lab](https://github.com/henriquematias82-ai/henrique-architecture-lab) to illustrate these controls using a synthetic approval requirement. The lab is independent of MyAprova and contains no customer code or data.

Run the tests and delivery gates locally with Python:

```bash
python -B -m unittest discover -v
python -B -m cases.agentic.harness --scenario all
```

The valid candidate passes both the scope and acceptance checks. The regression candidate passes scope checks but fails an independent acceptance test. A candidate that modifies the acceptance suite is rejected before its tests are executed. The 17 automated lab tests passed in the recorded local run.

These are deterministic fixtures, not a benchmark of live language models and not a reproduction of the corporate application. The next experiment is to run real provider adapters against an isolated synthetic task, measure the full cost including retries and human review, and report cost per accepted change.

**AI-assisted engineering is not about how much code an agent writes. It is about the ability to demonstrate that what changed is what was requested, and that what already worked still works.**

## Related research

A retrospective documentary study of seven Power Platform applications examining the evolution of AI-assisted software engineering towards an agentic factory. Open-access preprint, not peer-reviewed.

Matias, H. (2026). *Da prática individual à fábrica agêntica: evolução de uma metodologia adaptativa de engenharia de software low-code assistida por inteligência artificial*. Preprint, Zenodo. https://doi.org/10.5281/zenodo.25618762
