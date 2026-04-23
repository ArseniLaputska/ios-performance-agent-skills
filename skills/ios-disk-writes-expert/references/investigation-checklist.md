# Disk Writes Investigation Checklist

- [ ] Identify main storage and caching mechanisms.
- [ ] List all high-frequency write call sites.
- [ ] Determine whether payloads actually change between writes.
- [ ] Check commit / transaction frequency for databases.
- [ ] Check whether writes run on main thread or background queues.
- [ ] Confirm that cache policies (size, TTL) are reasonable.
- [ ] Capture before/after metrics from Organizer or profiling tools.
