# Sibling verification

The reader opens local HTML directly. The catalog stores the published revisions and source positions used to verify those links.

| Repository and default folder | Optional folder override | Pinned commit |
|---|---|---|
| linux | — | `ca536db95bbcd011d5d1ea53d417cf435885128c` |
| c-learn | C-lern | `551fb65622644b5a888488e3d5cab3757e185a85` |
| k8s-learn | — | `e65ac7f3aaef21a32b3e601b19d7d76113848fab` |
| docker-learn | — | `c2c0cc5d16081c2b0681a60ad4dd9a15d96ae4a8` |
| observability-learn | — | `b76e119d4a644a9b1d8edd218eb307688915722c` |
| terraform-learn | — | `8bf2a857179a4768d9e35a990fe57506fc4a803b` |
| aws-learn | — | `7a6723d795a808e01fbf643deac1dc9d4c94f43f` |
| cicd-learn | — | `cd09358b35b90db3f64f496d02c9f61c21752528` |
| distributed-systems-learn | — | `4d1b4cbecff662a6bdb340a07c6dc2c43e79839e` |
| perfomance-learn | performance-learn | `57af4b436f0a53fb222b9dd709e3821d80766c86` |

Choose **Progress → Offline practice** if you are missing sibling folders. File URLs cannot discover unavailable checkouts. The local exercises remain usable on their own.

Run `make siblings` with all ten repositories and their pinned Git histories. It checks the browser links, folder overrides, and the unique HTML element at each pinned line. The 117 assigned excerpts and 17 optional modules retain their original IDs. After updating a pin, resolve its anchors again before rebuilding.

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
