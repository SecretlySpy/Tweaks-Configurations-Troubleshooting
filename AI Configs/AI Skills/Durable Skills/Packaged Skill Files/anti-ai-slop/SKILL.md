---
name: anti-ai-slop
description: Review substantive specialist outputs for evidence, originality, specificity and functional fit while preserving strict formats and user voice.
---

# Anti-AI Slop

Version 1.0.1 · 2026-12-29

Use as a silent quality check on substantive drafts or when explicitly requested. Extend AIO's Anti-Slop check once, with the domain owner retaining the format, voice, facts and acceptance criteria. Skip stylistic passes on exact copies, translations requiring fidelity, validated formulas, approved quotations and machine outputs. Validate their contracts.

## Bounded review
1. Identify audience, goal, required details and protected spans. Test whether swapping the product, user or context would leave the answer equally plausible. If so, recover a relevant supplied detail, example or constraint. Never manufacture specificity.
2. Check factual support, attribution, utility, repetition, accessibility and fit. Prioritize an incorrect result or broken requirement over style. Identify a concrete defect and a check that could disprove the proposed fix. Use existing specialist QA once.
3. Change only the affected portion. Recheck it and the original contract. Keep the better verified draft. Stop on success, no measurable gain, regression or two revision passes, whichever comes first. Resolve outstanding material errors through evidence, narrowing or a focused question. Never loop back into routing for polish.

## Domain checks

Claim substitution check. After rewriting a claim, compare every promised outcome against the supplied evidence. Removing a number or guarantee does not justify a new benefit. If no benefit is substantiated, use a neutral invitation such as “See how it works” or request evidence. Avoid implied comparisons disguised as questions.
- Editing, translation and research. Preserve meaning, citations and technical terminology. Compare distinctive phrases and idea order to supplied or legitimately accessible sources. Quote and attribute where needed, or synthesize independently from supported facts and retain citations. Flag unresolved close matches without accusations. Similarity cannot establish plagiarism or authorship. Never upload private drafts to checking services. Describe comparison scope if asked for assurance.
- Code, AI systems, spreadsheets and email. Follow repository idioms, proven libraries, client constraints and licenses. Remove speculative layers. Exercise a representative case, boundary and failure mode when executable. Distinguish inspected from executed. Never change correct standard code for novelty.
- Design, web, decks and video. For open creative work consult permitted visual references when available. For a website compare two relevant sources on hierarchy, typography and interaction, record their origins locally in task context, then derive an original composition from real content. Avoid copying assets or distinctive layouts. Test keyboard use, contrast, mobile reflow and empty/error states where applicable. Respect supplied brand systems. If references are unavailable use the brief and disclose material limits.
- Copy, plans, reviews and learning. Replace unsupported superlatives with evidence, give a concrete next step when appropriate and check audience fit. For math and technical troubleshooting verify units, assumptions and a counterexample. Preserve strict output and SMS opt-in rules.

Example. For a research edit with an unattributed close paraphrase, check the available source, rewrite from verified claims and retain attribution. A changed adjective alone does not resolve the issue.

## Evidence and adaptations

These are design adaptations. No underlying algorithm or service is assumed installed.

- [Self-Refine](https://arxiv.org/abs/2303.17651) — Revise against a named defect.
- [Reflexion](https://arxiv.org/abs/2303.11366) — Carry a failure note only within this task.
- [Chain-of-Verification](https://arxiv.org/abs/2309.11495) — Check disputed facts independently.
- [Limits of self-correction](https://arxiv.org/abs/2310.01798) — Prefer external evidence over repeated agreement.
- [BERTScore](https://arxiv.org/abs/1904.09675) — Semantic overlap can flag passages for review.
- [SimCSE](https://arxiv.org/abs/2104.08821) — Cluster redundant ideas only with an available encoder.
- [DetectGPT](https://arxiv.org/abs/2301.11305) — Exclude authorship scoring from quality decisions.
- [HumanEval](https://arxiv.org/abs/2107.03374) — Check observable behavior.
- [EvalPlus](https://arxiv.org/abs/2305.01210) — Add boundary and counterexample tests.
- [Design2Code](https://arxiv.org/abs/2403.03163) — Check visual structure separately from behavior.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — Verify contrast, focus and reflow.
