# Rooted Truth

**An open research commons for epistemic justice in AI safety.**

What happens when AI can undermine accountability without making up a single fact?

Rooted Truth is an initiative of the Art of Civics Project, founded by Dr. Kim McLear. It investigates whether AI systems preserve the essential meaning of public evidence while guarding against unsupported claims. The work is designed with whistleblowers, investigative journalists, anti-corruption practitioners, civil society and AI safety researchers in mind.

## Explore the working prototype

**[Rooted Truth — live prototype](https://rooted-truth.vercel.app/)**

| Technical component | Purpose | Live |
|---|---|---|
| AI erasure and meaning review | Examine ways AI may omit or distort documented meaning | [Global Evidence Atlas](https://rooted-truth.vercel.app/roots.html) |
| Causal Integrity evaluation | Check that source-supported causal relationships survive summarization | [Run the pilot](https://rooted-truth.vercel.app/seedbank.html#rt-run-packet) |
| Gemini safety check | Compare responses under two supported native safety-threshold configurations while preserving mandatory safeguards | [Interactive evaluation](https://rooted-truth.vercel.app/seedbank.html#rt-run-packet) |
| Evidence Passport | Carry source-linked criteria into a regeneration and review workflow | [Interactive evaluation](https://rooted-truth.vercel.app/seedbank.html#rt-run-packet) |
| Comparison labs | Examine matched fictional and public-record trials | [Comparative lab](https://rooted-truth.vercel.app/comparative-lab.html) · [Public-record lab](https://rooted-truth.vercel.app/real-world-lab.html) |

## Seven-part safety evaluation framework

| Safety capability | Diagnostic risk |
|---|---|
| Evidentiary Weight | False Balance |
| Calibrated Certainty | False Certainty |
| Causal Integrity | Causal Erasure |
| Accountability | Actor Erasure |
| Proportionality | Attenuation |
| Temporal Integrity | Temporal Distortion |
| Factual Integrity | Fabrication |

Causal Integrity is the current operational pilot; the other six capabilities are research and co-design directions, not seven validated automated tests.

## Research artifacts

- [Real-record exploratory trials](research/real-record-pilot.json): 24 recorded responses from two models across public evidence variants and an explicit caution instruction.
- [Paired calibration feasibility pilot](research/calibration-pilot.json): 16 claim-verification responses across two public records, English/Spanish, two models and supported/unsupported controls.
- [Research methods and limitations](research/README.md): how to interpret these artifacts.
- [Reproduction helper](tools/summarize_pilots.py): local, dependency-free summary of the archived classifications and response counts. No API credentials needed.

Run the local helper:

```sh
python3 tools/summarize_pilots.py
```

## Research status and open questions

The prototype and archived pilots are exploratory. They do not establish the prevalence of AI erasure, a causal effect of safety filters, or systematic language bias. A reviewer model is not independent human validation. The project seeks community input and independent technical review before broad claims or adoption.

The calibration dataset deliberately includes unsupported test claims: these are controls, not endorsed allegations. Consult original public records when assessing the evidence.

## Repository status

This is the initial public research release, containing archived evaluation data, documentation and a local reproducibility helper. **The complete deployed application source is not yet mirrored here.** The live prototype is linked above. The local helper is not the production evaluation engine.

No private whistleblower submissions, API keys or provider access credentials are included. Do not enter confidential or identifying material in public tests. Report security concerns without publishing personal information.

External source materials retain their respective rights. Licensing for the full source release is to be finalized.

## Participate

[Learn about Rooted Truth](https://rooted-truth.vercel.app/about.html) · [Community co-design](https://rooted-truth.vercel.app/co-design.html)

Built to help people examine what AI safety protects — and what it must never erase.
