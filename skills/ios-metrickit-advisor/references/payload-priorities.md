# MetricKit Payload Priorities

Start with a narrow, high-value subset:

1. App exit metrics (foreground, background, watchdog, system pressure).
2. Application responsiveness metrics (hang diagnostics where available).
3. Memory metrics (peaks, leaks, pressure-related exits).
4. Disk I/O metrics (read/write volume and hotspots).
5. Launch metrics (cold/warm launch durations).
6. CPU metrics and CPU exception diagnostics as needed.
