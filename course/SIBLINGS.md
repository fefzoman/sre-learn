# Sibling audit and offline route

All ten published `main` tips were resolved with `git ls-remote` against
GitHub and matched the installed checkout heads. No sibling was changed and
no unpublished commit was selected. The untracked Kubernetes `books/`
directory was left alone. The separate `clearn/` scratch directory has no
commits or remote and is not a course checkout.

| Published repository / default folder | Installed folder | Verified GitHub commit | Verification |
|---|---|---|---|
| linux | linux | `ca536db95bbcd011d5d1ea53d417cf435885128c` | Unchanged; pinned and local links checked |
| c-learn | C-lern | `551fb65622644b5a888488e3d5cab3757e185a85` | Unchanged; pinned and local links checked |
| k8s-learn | k8s-learn | `e65ac7f3aaef21a32b3e601b19d7d76113848fab` | Unchanged; pinned and local links checked |
| docker-learn | docker-learn | `fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd` | `make verify` passed |
| observability-learn | observability-learn | `901f3ee7764d0746d147f593fd46f3a5b9fff708` | `make verify` passed |
| terraform-learn | terraform-learn | `026ef9c3525487376e365376116980384ea3e178` | `make verify` passed |
| aws-learn | aws-learn | `96c837c56d08fc3d60461b377325144c6cf49fe9` | `make verify` passed |
| cicd-learn | cicd-learn | `402d62bcdfca219a6770b100f23cc5eb45cfc2d8` | `make verify` passed |
| distributed-systems-learn | distributed-systems-learn | `39d7eb45115579672472a5217430a0cf46b246e0` | `make verify` passed |
| perfomance-learn | performance-learn | `f3be3b223f951e069976797f421dd9822edf29f2` | `make verify` passed |

The seven suites ran in temporary checkouts at the published commits.
The foundation courses' own suites and optional live integrations were not run.

[The link catalog](links.json) has 304 distinct pinned references. All 134
assigned and optional excerpt lines moved. Their one-based GitHub lines come
from the opening tags of the unique IDs in the exact pinned files. The
117 assigned excerpts and 17 optional subjects are unchanged. Local links
keep semantic fragments instead of GitHub line numbers.

Use **Progress → Local lessons** with the published folder names by default.
For the legacy layout, select `C-lern` and/or `performance-learn` in the
folder overrides. The browser uses direct navigation from `file://`; it
cannot detect an absent sibling. Use **GitHub source** or **Offline practice**
for missing siblings. The offline route uses the excerpt objective and
checked-in command sheet; do not mark an unexercised lab as live-verified.

`make siblings` checks the generated browser and Markdown references. It
checks exact pinned source positions and local destinations against real
Git histories, preferring canonical folders and using the configured aliases
when those folders are absent. A GitHub source link is not a hosted rendered
lesson.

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
