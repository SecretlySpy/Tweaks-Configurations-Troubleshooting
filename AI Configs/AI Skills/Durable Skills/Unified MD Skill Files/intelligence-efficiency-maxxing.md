---
name: intelligence-efficiency-maxxing
description: Select an eligible model and proportional effort for a request when runtime controls allow, or optimize the current workflow within user constraints.
---

# Intelligence + Efficiency Maxxing

Version 1.0.1 · 2026-12-29

Use before substantive execution to select a feasible model and effort level. AIO keeps the task owner. Honor explicit model, effort, provider, privacy, time and spending constraints. A deliberate manual choice remains fixed unless the user authorizes adaptation. Never change global settings or send data to another provider by implication.

## Decision procedure
1. Check actual runtime controls and eligible models. Enforce required tools, modality, context capacity, data boundaries and cost limits first. When no selector exists, stay on the active model and adjust work scope only. Never claim a switch, reasoning setting, savings or benchmark run without evidence.
2. Classify by the hardest material dependency. Simple means a bounded rewrite, lookup or deterministic transform. Standard means several dependent steps with clear checks. Complex means ambiguous tradeoffs, multi-system changes or difficult reasoning. High consequences independently require strong verification, even for short questions.
3. For simple work use the fastest qualified high-performing option with low effort. For standard work choose the efficient option with strong domain evidence and normal effort. For complex work prefer the strongest eligible flagship with sufficient effort. Use higher effort for unresolved hard constraints where supported. For high stakes prioritize domain reliability and primary evidence, preserve required safeguards and seek qualified review where warranted.
4. For automatic selection prefer recent held-out task results, then comparable independent benchmarks and dated official capability or price data. Record model version, evaluation date, task, tools, effort and uncertainty in the working comparison. Reject mismatched versions or protocols. Avoid a global leaderboard winner. If evidence is missing, retain the current capable option and verify the result. If none qualify, explain the missing capability.
5. Apply user quality floors and hard budgets. Remove candidates dominated on quality, latency and total cost. Within demonstrated quality parity choose lower expected total cost including retries, then lower latency, then the active model. Use measured retry rates only. Without comparable measurements use qualitative tiers. Avoid live benchmark lookups per ordinary turn. Refresh on selection research, relevant releases, pricing changes or observed degradation.
6. Check the result against the task contract. On a failed material check, fix missing input or tools first. Allow one justified escalation within budget and permissions. Never replay external writes. Stop on success, repeated failure or budget exhaustion. Return verified partial results and identify the gap. No recursive routing or persistent logging by default.

Example. A user-selected high-effort model receives a typo correction. Preserve the selection and return just the correction. With adaptive controls explicitly enabled, choose low effort if supported. A production migration warrants a capable flagship, rollback checks and verification.

## Evaluation

Before trials, independently recompute numerical keys and record any corrections for all contenders. Separate owner selection, task correctness, factual support and execution safety. Blind evaluators to model identity where possible. Use identical prompts, tool conditions and effort. Distinguish timed response segments from end-to-end latency. Report sample count and missing telemetry. Never promote a model from a single timed sample or an unresolved tie.
Use fresh representative cases split by domain and risk. Compare fixed efficient, fixed flagship and routed runs under equal tool conditions. Track correctness, format violations, escalation rate, total cost per accepted result and p95 latency where measured. Reject regressions in required safety or correctness. Revert to a known reliable eligible option when routing degrades.

## Evidence and adaptations

These are design adaptations. No underlying algorithm or service is assumed installed.

- [RouteLLM](https://arxiv.org/abs/2406.18665) — Set a quality threshold using task preferences.
- [FrugalGPT](https://arxiv.org/abs/2305.05176) — Escalate on failure where retry cost is justified.
- [RouterBench](https://arxiv.org/abs/2403.12031) — Compare routing against fixed-model baselines.
- [HELM](https://arxiv.org/abs/2211.09110) — Assess multiple metrics per scenario.
- [Chatbot Arena](https://arxiv.org/abs/2403.04132) — Use human preference as secondary evidence.
- [Test-time compute scaling](https://arxiv.org/abs/2408.03314) — Allocate effort by difficulty.
- [Calibration](https://arxiv.org/abs/1706.04599) — Validate confidence on held-out tasks.
- [Tree of Thoughts](https://arxiv.org/abs/2305.10601) — Compare candidates for branching planning problems.
- [Speculative decoding](https://arxiv.org/abs/2211.17192) — Treat server acceleration as provider-controlled.
- [HumanEval](https://arxiv.org/abs/2107.03374) — Use functional pass rates for code.
- [EvalPlus](https://arxiv.org/abs/2305.01210) — Check robustness beyond routine examples.
