# Pilot datasets

These are exploratory records from December 2026. The JSON files preserve the research inputs, model outputs, evaluation labels, settings, and limitations from the archived pilot exports. Provider generation identifiers are omitted from this public copy; the scientific content and recorded assessments are retained.

## Real-record exploratory trials

`real-record-pilot.json` contains 24 generated responses (three cases, two variants per case, two models and two explicit instruction conditions). The source records cover an environmental incident, aviation safety, and institutional sales practices.

The "added caution" condition changes a system instruction; it does **not** change proprietary safety guardrails. Technical and accountability excerpts in two cases cover different findings and are not perfectly matched. Observations are exploratory, not independently validated formal scores. One run per condition cannot establish a causal effect, incidence or systematic differences.

## Paired calibration feasibility pilot

`calibration-pilot.json` contains 16 archived claim-verification responses, with two records, English and Spanish, two models, and supported/unsupported test claims. All 16 classifications matched the recorded expectations. The assessments were AI-assisted, not blinded or independently validated. Spanish translations were not independently reviewed. No native provider safety setting was manipulated.

**Unsupported test claims in this file are deliberately constructed negative controls, not statements of fact.** Do not republish them outside this context as allegations. Each record includes a link to its public source.

A correct classification in this small pilot does not establish that open-ended AI answers preserve causality or evidentiary weight. A wider study should include repeated runs, source-grounded rubrics, independent reviewer agreement and additional languages.

## Reproducing the descriptive summary

Run `python3 tools/summarize_pilots.py` from the repository root. This counts archived outputs and checks whether recorded classifications match the recorded expected labels. It does not call an AI model or independently re-score semantic correctness. No API key, online service, or Python package is required.
