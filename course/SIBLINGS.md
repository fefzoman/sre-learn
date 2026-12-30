# Sibling audit and offline route

The installed seven-course inventories match the supplied audit: 117 assigned
IDs, 17 optional IDs, no remapping or duplicates. [The link catalog](links.json)
records the actual pinned commits, path, exact-case fragment and source line.
Detailed experiments and full paths remain in the sibling courses; this course
uses the excerpt goal and one local service record, not another schedule.

| Published repository | Looked up locally | Result |
|---|---|---|
| linux | linux | Found |
| c-learn | c-learn | Missing canonical directory. Pin, files and anchors verified read-only in the installed C checkout under a legacy folder name. The reader links to local SRE fallback instead of that folder. |
| k8s-learn | k8s-learn | Found |
| docker-learn | docker-learn | Found |
| observability-learn | observability-learn | Found |
| terraform-learn | terraform-learn | Found |
| aws-learn | aws-learn | Found |
| cicd-learn | cicd-learn | Found |
| distributed-systems-learn | distributed-systems-learn | Found |
| perfomance-learn | performance-learn | Found via explicit alias; published slug remains unchanged. |

`make siblings` reports the missing canonical C directory; every other pinned
destination and local fragment passed. A web link means pinned Git source, not
a published or reachable site check. If any sibling is unavailable, use the
offline start, explicit excerpt objective and command sheet; do not mark an
unexercised external lab as live-verified.

## Read-only contract comparison

After running local fixture checks, exercised the supplied body rows against
the installed Docker and C checkers (compiled into this checkout only) and the
Observability, Terraform, AWS, CI/CD, Distributed Systems and Performance byte
functions. All eight agreed for all 12 byte-bearing rows (including repeat
bodies for different timestamps). Inspected the Linux report diagnostic and
Kubernetes capstone contracts: Linux checks service behavior, not exchange-v1
report bytes; Kubernetes uses its own transaction envelope with ten keys and
amounts totaling 55, not three report records.

The classifiers are not wire-compatible merely because they accept the same
bytes. The following differences are from source inspection; full sibling
service runs were not performed:

- Docker uses published attempt metadata and distinguishes old/future keys and
  transport failure. The local observer owns the offered check ID and reports
  wrong-interval or unknown separately from transport outcome.
- Observability calls no observation missing and combines stale/wrong-source.
  Map missing to a confirmed miss only when reader coverage is proven.
- Terraform collapses early, late, wrong key and bad bytes into bad;
  AWS uses pass/fail and additionally checks the observed attempt ID.
- CI/CD uses uppercase labels, combines wrong source/interval, and combines
  early/late into outside-window. Its exchange function does not infer unknown
  from a null observation on its own.
- Distributed Systems takes expected metadata from the caller while checking
  a file; it cannot independently detect stale/wrong-source with valid bytes.
- Performance checks visible key before timing and accounts for duplicate
  successes across attempts; its classifications track a benchmark cohort.
  Do not sum repeat attempts into the SLO denominator.
