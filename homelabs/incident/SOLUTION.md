# Controller and debrief · spoilers

The first fault is B republishing the 08:50 payload under a healthy endpoint.
The second is an independent reader restart with no successful sample afterwards.
The valid 09:02 body does not rule out stale data. Lack of subsequent samples
does not mean success or prove the publisher stayed broken. Offer the baseline
after the learner asks for source/schedule metadata and reader coverage.

Run the controller with the requested action. Either action alone fails to
produce two *verified* fresh deliveries. With both repaired, the 09:22 read is
a manual late repair of 09:00; only 09:30 and 09:40 are good. The 09:10 scheduled key remains unknown without additional independent history. Never replace 09:00's miss.
A good decision freezes B, verifies the rollback artifact A and restores the
reader, then releases only after reconciling new observations. Example status:
“09:00 inventory missed its deadline; stale data was served. Release held.
The old interval is repaired late; fresh delivery not yet verified. Next update
09:41 UTC.” Do not count a health check as coverage.

Regression follow-ups: publisher owner adds a stale metadata test against correct
bytes before promotion; observer owner asserts reader loss is unknown, surfaces
coverage loss, and tests recovery with two new on-time keys. Reset by running
the baseline again, not deleting any work.
