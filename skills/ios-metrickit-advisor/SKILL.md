---
name: ios-metrickit-advisor
description: Decide when and how to integrate MetricKit into an iOS app, and design a minimal telemetry pipeline that complements existing tools like Firebase or custom analytics.
---

# iOS MetricKit Advisor

Use this skill when you want **Apple-reported system telemetry** (exits, hangs, CPU, memory, disk I/O, responsiveness) to complement existing monitoring such as Firebase Performance or custom analytics.

## When to use

- After initial Organizer investigations still leave questions unanswered.
- When you want daily aggregates of app exits, hangs, or resource usage by version and device class.
- When you plan to debug hard-to-reproduce performance bugs in the wild.

## Responsibilities

When this skill is active, it should:

1. Decide whether MetricKit is worth the complexity for the current project and team.
2. Identify **which questions MetricKit can answer** that existing tools cannot (e.g. system-pressure exits, on-device hang diagnostics).
3. Propose a minimal integration plan:
   - `MXMetricManagerSubscriber` setup.
   - Handling of metric and diagnostic payloads.
   - Serialization into a stable envelope (see `schemas/metrickit-payload-envelope.schema.json`).
   - Routing into an existing backend or temporary debug endpoint.
4. Define how engineers will **inspect and act on** MetricKit data.

## Guardrails

- Do not add heavy or blocking work to app startup when integrating MetricKit.
- Avoid noisy or unstructured logging; plan payload storage up front.
- Treat MetricKit as **complementary** to tools like Firebase, not as a replacement.

## Expected output

Using the checklist in `references/integration-checklist.md`, produce:

- A yes/no decision on adopting MetricKit now.
- A list of priority payloads to enable first.
- A bootstrap location in the app where subscribers should be registered.
- A plan for storing and inspecting payloads.
