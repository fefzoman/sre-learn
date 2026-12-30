# Shared v1 controls

Compare the raw files byte-for-byte; don't normalize line endings. The three IDs
are exact records in any order, with LF separators and at most one terminal LF.
The delivery key is (source, scheduled UTC start); each offer has a unique attempt
ID. A reader's successful observation must be at or after the start and strictly
before start + 600 s. A producer receipt does not substitute for a reader.
Unknown timestamps are JSON null. Body and delivery are independent verdicts.

| Scenario | Expected delivery |
|---|---|
| −1, 0, 599, 600 seconds | early, good, good, late |
| Old interval, wrong source, no reader | wrong-interval, wrong-source, unknown |
| Duplicate, CRLF, extra LF, missing ID, NUL, corrupt ID | invalid |

The separate transaction manifest has ten unique effects totaling 55, three
identical replays and one conflicting retry (#10, amount 999). Its amounts are
not the IDs in any report body.
