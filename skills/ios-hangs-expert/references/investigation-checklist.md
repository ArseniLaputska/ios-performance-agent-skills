# Hangs Investigation Checklist

- [ ] Identify the exact user flow and screen where hangs occur.
- [ ] Correlate hangs with specific app versions and devices.
- [ ] List main-thread work near hang times (database, network, parsing, layout).
- [ ] Check for repeated heavy initialization (e.g. schemas, caches) on hot paths.
- [ ] Verify scheduler usage in async/Rx/Combine code.
- [ ] Capture profiling evidence (Instruments, diagnostics) for before/after comparison.
