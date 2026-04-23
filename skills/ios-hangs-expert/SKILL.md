---
name: ios-hangs-expert
description: Track down UI hangs and main-thread stalls in iOS apps using Xcode Organizer, diagnostics, and profiling. Use when users report unresponsiveness or Organizer shows Hang diagnostics.
---

# iOS Hangs Expert

Use this skill to understand **why the UI stops responding** and to reduce time spent blocking the main thread or critical queues.

## Typical triggers

- Xcode Organizer reports app hangs or responsiveness issues.
- Users experience freezes during navigation, scrolling, or background-to-foreground transitions.
- Heavy work is suspected on the main thread (database access, JSON parsing, network callbacks).

## Investigation focus

When this skill is active, it should:

1. Start from the **user flow** where hangs are observed: launch, resume, login, navigation, or specific screens.
2. Identify work that runs on the main thread around hang timestamps:
   - Synchronous database initialization or queries.
   - Expensive JSON decoding or data transformation.
   - Heavy `UserDefaults` or keychain access.
   - Layout work, Auto Layout thrashing, or large view hierarchy updates.
3. Use Xcode Organizer, runtime logs, and Instruments (Time Profiler, Main Thread Checker, Points of Interest) to confirm.
4. Propose options to:
   - Move heavy work off the main thread.
   - Cache or precompute results.
   - Spread work across frames or background tasks.

## Guardrails

- Do not off‑load work that must be synchronous for correctness (e.g. security‑sensitive checks) without considering implications.
- Avoid introducing new races or inconsistent state when moving work off the main thread.
- Preserve predictable launch and navigation sequences.

## Expected output

Use the template in `references/recommendation-format.md` to summarize:

- Main blocking path hypothesis.
- Exact classes/methods involved.
- Proposed mitigation (move, cache, split, or simplify work).
- Validation strategy (profiling, Organizer, user repro).
- Risks and trade‑offs.
