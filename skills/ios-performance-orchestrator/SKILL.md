---
name: ios-performance-orchestrator
description: Coordinate iOS app performance investigations across disk writes, hangs, terminations, and MetricKit. Use when a developer wants an end-to-end workflow to understand production performance issues before making code changes.
---

# iOS Performance Orchestrator

Use this skill as the **entrypoint** for real‑world performance investigations in existing iOS apps.
It does not change code directly. Instead, it:

- Guides evidence collection from Xcode Organizer, Instruments, logs, and telemetry.
- Delegates focused analysis to the disk‑writes, hangs, terminations, and MetricKit skills.
- Enforces a clear loop: **Observation → Hypotheses → Proof plan → Fix plan → Validation → Risks**.

## When to use this skill

Use `ios-performance-orchestrator` when:

- You see red or yellow signals in Xcode Organizer (Disk Writes, Hangs, Terminations, Energy, etc.).
- You suspect the app is doing too much work in the background or on the main thread.
- You want a **structured investigation** instead of isolated tweaks.
- You plan to introduce MetricKit but want to tie it to concrete questions.

## Non-negotiable rules

- Start in **investigation mode**. Do not edit source files or project settings until there is a root‑cause hypothesis.
- Treat Xcode Organizer and MetricKit as evidence, not the whole story.
- Prefer small, reversible, measurable changes.
- Preserve user‑visible behavior unless explicitly asked to change it.
- Always define how success will be measured before implementing a fix.

## Phase overview

1. **Disk writes** — identify wasteful I/O and storage hot paths.
2. **Hangs** — track down responsiveness issues and main‑thread blocking work.
3. **Terminations** — understand non‑user exits, especially background system‑pressure terminations.
4. **MetricKit** — decide whether MetricKit is needed, and where to integrate it.

The orchestrator decides which of the specialized skills to call based on the evidence.

## Required structure for every investigation

For each performance concern, follow this template:

1. **Observation**  
   - What exactly shows up in Organizer, logs, traces, or telemetry?  
   - Which app versions, devices, or flows are affected?

2. **Hypotheses**  
   - 2–5 concrete root‑cause candidates.  
   - Each tied to specific subsystems, classes, or methods.

3. **Proof plan**  
   - Which logs, Instruments sessions, additional Organizer views, or experiments will prove or disprove each hypothesis?  
   - What observable signal should change if a hypothesis is correct?

4. **Fix plan**  
   - The smallest safe change that addresses the root cause.  
   - What behavior must remain unchanged.  
   - Expected impact on users and on performance metrics.

5. **Validation**  
   - How to verify correctness (tests, manual repro, targeted scenarios).  
   - How to verify performance impact (before/after Organizer snapshots, metrics, or benchmarks).

6. **Risks**  
   - Regression risks and monitoring needed after rollout.

## Output expectations

For each delegated skill run, expect a short written report that fits the structure above.
At the end of the full workflow, the orchestrator should assemble an **overall performance summary** using the template in `references/orchestration-report-template.md`:

- What was investigated.
- What root causes were identified.
- Which fixes are proposed or implemented.
- How they will be validated.
- What follow‑up work remains.
