# iOS Performance Agent Skills

Agent Skills pack for Codex-style AI coding tools, focused on diagnosing and improving **runtime performance** of iOS apps in production.

The skills are designed to work together:

- Analyze **disk writes** and storage hotspots.
- Track down **UI hangs** and responsiveness issues.
- Investigate **non‑user app terminations**.
- Decide when and how to adopt **MetricKit** for system telemetry.
- Orchestrate the whole workflow end‑to‑end.

The layout follows the multi‑skill structure used by the Xcode Build Optimization and Swift Testing skills.

```text
ios-performance-agent-skills/
  README.md
  AGENTS.md
  skills/
    ios-performance-orchestrator/
      SKILL.md
      references/
        orchestration-report-template.md
      schemas/
        investigation-report.schema.json
      scripts/
        generate_report_stub.py
    ios-disk-writes-expert/
      SKILL.md
      references/
        investigation-checklist.md
        recommendation-format.md
    ios-hangs-expert/
      SKILL.md
      references/
        investigation-checklist.md
        recommendation-format.md
    ios-terminations-expert/
      SKILL.md
      references/
        investigation-checklist.md
        recommendation-format.md
    ios-metrickit-advisor/
      SKILL.md
      references/
        integration-checklist.md
        payload-priorities.md
      schemas/
        metrickit-payload-envelope.schema.json
      scripts/
        metrickit_payload_stub.py
```

Each folder under `skills/` is a standalone Agent Skill directory with its own `SKILL.md` file plus optional `references/`, `schemas/`, and `scripts/`.

## How to use

1. Copy the `skills/` directory into a place where your AI coding tool can find Agent Skills.
   - For example, into a repo‑local `skills/` folder or your global Codex skills directory.
2. Start from **`ios-performance-orchestrator`** when you want an end‑to‑end investigation:
   - Mention it explicitly (e.g. `use ios-performance-orchestrator`) or let the tool auto‑select it based on the description.
3. The orchestrator will decide when to call the more focused skills for disk writes, hangs, terminations, and MetricKit.

The skills are intentionally **project‑agnostic**: they reference Xcode Organizer, Instruments, and MetricKit, but they do not assume any specific app architecture or repository layout.
