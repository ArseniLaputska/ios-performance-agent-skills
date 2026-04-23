---
name: ios-terminations-expert
description: Analyze non-user-initiated app terminations, especially background exits due to system pressure, using Xcode Organizer and telemetry. Use when Organizer shows frequent terminations or users report unexpected app restarts.
---

# iOS Terminations Expert

Use this skill to understand **why iOS kills the app**, with emphasis on background terminations and system pressure exits.

## Typical triggers

- Xcode Organizer shows elevated background terminations (System Pressure, Task Timeout, or Other).
- Users report that the app restarts instead of resuming from where they left off.
- You suspect memory pressure or heavy background work.

## Investigation focus

When this skill is active, it should:

1. Determine which termination categories dominate (System Pressure, Task Timeout, or Other).
2. Map what remains active when the app goes to background:
   - In‑memory caches and large data structures.
   - Database connections and file handles.
   - Live sockets, background tasks, timers, and notifications.
3. Inspect lifecycle hooks (`applicationDidEnterBackground`, `sceneDidEnterBackground`, etc.) for cleanup and throttling.
4. Identify opportunities to:
   - Release or shrink optional caches and transient state.
   - Pause or cancel non‑critical background work.
   - Improve state restoration so more work can be safely deferred.

## Guardrails

- Do not break push handling, deep links, or legitimate background refresh flows.
- Avoid over‑cleaning that forces unnecessary cold starts without measuring impact.
- Coordinate lifecycle changes with product expectations for resume behavior.

## Expected output

Use the template in `references/recommendation-format.md`:

- Likely termination cause(s) and evidence.
- Heavy resources or flows that can be changed.
- Proposed cleanup or throttling strategy.
- Validation plan (Organizer trends, manual testing, telemetry).
- Risks, including user‑visible behavior changes.
