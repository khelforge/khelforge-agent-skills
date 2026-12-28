---
name: research-engineering
description: Design and reproduce empirical software and systems research. Use for literature synthesis, research gaps, experiments, baselines, dataset curation, evaluation protocols and defensible reporting.
license: MIT
---

# Research engineering

Turn the question into a claim that a specific observation could contradict. Name the population, comparison, intervention or exposure, unit of analysis and primary outcome. Separate exploratory questions from confirmatory hypotheses. Keep sensitive records and unpublished material in the authorized environment.

## Establish the evidence

1. For literature work, record search sources, exact terms, date range and inclusion criteria. Deduplicate preprints and published versions. Inspect primary methods and results before relying on a claim. Record the population, baseline, metric, limitations and location in the source. Distinguish an unsearched area from a supported research gap.
2. Define the sampling frame and exclusions before inspecting outcome differences. Check permissions and provenance. Use a split that respects time, shared origin and near duplicates. In repository studies, keep siblings, forks and variants from leaking across comparison groups.
3. Select meaningful baselines, a common budget and a fair stopping rule. Match inputs and evaluation environments. Record seeds, revisions, tool versions, hardware, failures and retries. Develop on separate pilot data and preserve the held-out evaluation.
4. Define the analysis before the main run. Choose paired comparisons for matched units and account for repeated observations within the same project. Report denominators, effect sizes, uncertainty and sensitivity to exclusions. Keep timeouts and invalid outputs visible. Avoid treating repeated calls on one case as independent projects.

## Verify

Reproduce one result from raw inputs in a clean environment. Check labels and metric calculations on a hand-worked subset. Include a negative control or ablation that tests whether the proposed mechanism matters. Investigate a result that would change direction under a reasonable alternate analysis.

## Deliver

Provide the requested protocol, evidence table, experiment or report with traceable citations, reproducible commands, result artifacts, limitations and open questions. Separate measured outcomes from estimates and proposed work. Never invent a citation, completed run, publication decision or causal inference.
