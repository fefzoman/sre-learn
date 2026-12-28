# sre-learn

A 12-week, 432-hour SRE field course for a data platform engineer. Start with a deliberately incomplete C checker. End with an incident review that accounts for every expected ten-minute delivery. Linux, C and Kubernetes retain their own courses. This repository owns the reliability theory, sequence, integration exercises and evidence.

## Start locally

1. Open [index.html](index.html) in a browser after extracting or cloning. It works offline. Use the sidebar to select a week and **Progress** to switch between local lessons and commit-pinned GitHub source links. GitHub's web UI shows the source of HTML files.
2. Keep [linux](https://github.com/fefzoman/linux), [c-learn](https://github.com/fefzoman/c-learn), [k8s-learn](https://github.com/fefzoman/k8s-learn) and sre-learn in the same parent folder for local links. Run `make siblings` from this checkout to check local destinations. The independent source courses can evolve without changing this repository.
3. For weeks 1–4 use [foundations.html](foundations.html) for the 24 daily assignments and full Minikube instructions. Its daily records are separate from the weekly assessment. Export each tracker separately. Later weeks include daily assignments in the main guide.
4. Run the commands in the weekly lab sheets from the repository root unless instructed otherwise. The detailed foundations workbook has its own command directory, `homelabs/foundations/`. Store sanitized personal records in `local-evidence/`, which Git ignores.

Use a Linux VM. The initial local checks need Python 3.10+, Make, a C17 compiler, POSIX and loopback. A compatible Minikube driver, kubectl and Helm are needed for cluster work. Follow k8s-learn's profile and namespace setup. Never run against a shared cluster. Review the environment and the negative tests before applying any YAML. The reference image builds locally. Never apply the whole manifest directory.

```bash
make test
python3 homelabs/operations/lab.py ledger
```

## Course map

Monday to Thursday cover three two-hour subjects daily. Friday combines the tracks in a six-hour lab. Saturday has two hours for lab completion, two for a timed assessment and two for documentation. Sunday is free. The 36 hours include the readings and starter experiments.

| Week | Theory and homelab |
|---|---|
| 01 | [Define the promise before reading the logs](index.html#week-01) |
| 02 | [Idempotency, atomic publication and operational toil](index.html#week-02) |
| 03 | [Deadlines, shutdown and failure attribution](index.html#week-03) |
| 04 | [Black-box monitoring and the first failing layer](index.html#week-04) |
| 05 | [Capacity, redundancy and correlated failures](index.html#week-05) |
| 06 | [Design SLIs, error budgets and useful alerts](index.html#week-06) |
| 07 | [Cloud failure boundaries and recovery objectives](index.html#week-07) |
| 08 | [Release engineering, canaries and safe rollback](index.html#week-08) |
| 09 | [Bound concurrency and propagate cancellation](index.html#week-09) |
| 10 | [Durable effects, retries and restoration](index.html#week-10) |
| 11 | [Capacity, burn rate and overload control](index.html#week-11) |
| 12 | [Lead an incident and verify recovery](index.html#week-12) |

## What counts as evidence

Use the [objective](templates/objective.md), [evidence](templates/evidence.csv), [release](templates/release.md) and [incident](templates/incident.md) templates. A correct replay repairs the ledger. It cannot retroactively meet the original deadline. A local model or an unavailable prerequisite should be recorded as SIMULATED or BLOCKED until a live test succeeds. Use the final assessment in index.html for scoring.

- The first four weeks include C references, a Dockerfile, synthetic fixtures, tests and ten Kubernetes manifest files. Read [the kit notes](homelabs/foundations/README.md) before running.
- Weeks 5–8 include a placement model, a local metrics server with Prometheus rules, a provider-free Terraform exercise and a release decision model. AWS and hosted release approval remain design and supervised extension work. There are no paid cloud calls in the starter exercises.
- Week 9 includes a standalone Go 1.22+ HTTP client with timeout and loopback tests. Run `make go-test` and, with cgo and a supported compiler, `make race`. The bounded worker pool is a learner extension.
- Weeks 10–12 include a SQLite snapshot and replay drill, a PostgreSQL reconciliation script, capacity and budget experiments, and an incident scenario. The full K17 pipeline, dashboard, Helm chart and integrated release workflow are learner deliverables. Local models do not verify them.

## Maintain this course

The generated [index.html](index.html) is checked in. Edit the HTML fragments under `lessons/` and `homelabs/`, the later daily plans in `course/plan.txt` and the topic map in `course/weeks.json`. The builder inserts the fragments into each weekly page; preview them through `index.html`, not by opening the fragments directly. The plan stores five lines per week for weeks 5–12. These are title and objective, three track lines with four daily tasks each, then lab, assessment and evidence. A vertical bar separates fields. Edit foundations.html directly for the first month's detailed plan. Keep pinned and local targets together. CSS, layout and the progress script are in assets.

```bash
make build
make verify
make siblings
```

The checker validates internal file and fragment targets. With siblings installed it also validates the rendered source pages and anchors. It does not use network requests. Review source changes before refreshing a commit in course/links.json or the independent pinned references in foundations.html.

Both HTML pages use the local Fieldnotes stylesheet, `assets/design-system.css`, from linux (`da87e82`). The SRE course and workbook styles only add their own layout and tracker rules.
