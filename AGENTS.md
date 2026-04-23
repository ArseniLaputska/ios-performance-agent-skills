# Agents Guidance for iOS Performance Skills

These skills provide expert workflows for investigating performance issues in iOS apps. They are meant for **bugfix and optimization work in existing projects**, not for greenfield app creation.

When in doubt, start with:

- `ios-performance-orchestrator` — coordinates the other skills and enforces an investigation → fix → validation loop.

General expectations:

- Always benchmark or gather evidence before changing code.
- Prefer root‑cause fixes over speculative patches.
- Preserve user‑visible behavior unless the task explicitly asks to change it.
- Treat Xcode Organizer and MetricKit as production evidence, but verify with local repro and profiling where possible.
