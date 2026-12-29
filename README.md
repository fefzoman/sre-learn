# SRE for data platforms

**[Start here · Linux, C and Kubernetes study plan](STUDY-PLAN.md)**

[Day 1 · Exact lesson sections](CURRICULUM.md#day-1) · [Begin chapter 01 · Service ownership and reliability](CURRICULUM.md#week-01) · [Full curriculum](CURRICULUM.md) · [Lab setup](CURRICULUM.md#setup)

A buyer uses an inventory report every ten minutes. One morning the worker exits successfully and the dashboard shows three records. One product is missing. Your first job is to explain how that happened. Your last is to lead an incident, recover the missing work and prove the buyer can trust the report again.

Follow **one chapter each week for 12 weeks**. Each chapter teaches a reliability concept, works through a decision, gives you six days of practice, then asks for a demonstration. The same service record grows throughout the course.

## What to study across the three repositories

Use the [three-repository map](STUDY-PLAN.md#twelve-week-map) to see the lesson numbers side by side. Choose a week for its Linux, C and Kubernetes outcomes. Select a **day** for exact section links, exercises and evidence. The local reader has the same **Three-repo plan** in its sidebar.

| First month | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [01](STUDY-PLAN.md#plan-01) | Processes, streams and builds | Objects, pointers and exit status | Pods, reconciliation and Jobs |
| [02](STUDY-PLAN.md#plan-02) | Inodes, permissions and file I/O | Memory, parsing and validation | Configuration, identity and volumes |
| [03](STUDY-PLAN.md#plan-03) | Services, cgroups and tracing | Signals, allocation and debugging | Termination, rollouts and resource limits |
| [04](STUDY-PLAN.md#plan-04) | Routing, DNS and sockets | TCP and content checks | Services, readiness, ingress and TLS |

## What to study next

| Part | Sequence | What you can demonstrate |
| --- | --- | --- |
| 1 · Define reliability | [01 Ownership](CURRICULUM.md#week-01) → [02 SLIs and correctness](CURRICULUM.md#week-02) → [03 SLOs and error budgets](CURRICULUM.md#week-03) | Specify a usable delivery, measure every expected interval and decide whether a release can risk one miss. |
| 2 · Detect and diagnose | [04 Observability](CURRICULUM.md#week-04) → [05 Capacity and failure domains](CURRICULUM.md#week-05) → [06 Alerting and burn rate](CURRICULUM.md#week-06) | Isolate a fault, quantify surviving capacity and decide when to wake an operator. |
| 3 · Contain failures | [07 Recovery objectives](CURRICULUM.md#week-07) → [08 Canary releases](CURRICULUM.md#week-08) → [09 Deadlines and retries](CURRICULUM.md#week-09) | Rehearse recovery, stop an unsafe change and bound its impact on dependencies. |
| 4 · Recover and operate | [10 Durable effects](CURRICULUM.md#week-10) → [11 Overload and toil](CURRICULUM.md#week-11) → [12 Incident command](CURRICULUM.md#week-12) | Reconcile replayed data, keep current work flowing and lead a timed incident. |

## How to follow the course

Read [CURRICULUM.md](CURRICULUM.md) here on GitHub or open **index.html** from a local checkout for the interactive reader. Both editions have the same lessons, assignments and commands. Start with the chapter question. Attempt the worked problem before revealing the answer. Open the study days in order and use the lab commands when prompted. Finish at the assessment and keep your evidence for the next chapter.

The plan budgets **36 hours per week**. Monday through Thursday cover three two-hour blocks a day. Start Monday with SRE theory. Friday integrates the tracks. Saturday has two hours each for lab completion, independent assessment and review. Sunday is free. The first four weeks mix Linux, C and Kubernetes daily. Later weeks bring in cloud design, Terraform, automation, Go, PostgreSQL and on-call practice.

Use [linux](https://github.com/fefzoman/linux), [c-learn](https://github.com/fefzoman/c-learn) and [k8s-learn](https://github.com/fefzoman/k8s-learn) as supporting courses. Follow the assigned excerpts as needed. For rendered links, keep all four folders side by side and choose **Progress → Local lessons**. GitHub source links point at specific revisions.

## First session

Use a Linux VM with Python 3.10+, Make, a C17 compiler and loopback networking. From this repository’s root, predict which inputs will return zero. Capture the status immediately.

```bash
make -C homelabs/foundations bin/count
for name in good short duplicate; do
    homelabs/foundations/bin/count < "homelabs/foundations/data/$name.txt"
    printf '%s exit=%s\n' "$name" "$?"
done
```

Write down who could detect the missing product. Carry that answer into the [objective template](templates/objective.md). Before cluster work, follow the [profile setup](CURRICULUM.md#setup) and [kit notes](homelabs/foundations/README.md). Use dedicated disposable Minikube profiles, kubectl and a compatible driver. Inspect each context and manifest before use. Never apply an entire manifest directory or run these drills against shared infrastructure.

## Progress and evidence

The reader resumes at the first unfinished day of the first unpassed week. **Progress** exports one JSON file with 216 blocks, 72 sets of daily notes and 12 weekly decisions. Back up before moving a checkout. Older weekly and month-one records are read automatically where the browser can access them. You can import their original JSON files separately. If local file storage is isolated, open **foundations.html** in the original folder and browser to export the older daily data. Existing marks retain their original meaning. Recheck earlier work against the revised assessments.

Use [evidence](templates/evidence.csv), [release](templates/release.md) and [incident](templates/incident.md) records. Save sanitized work under the ignored local-evidence/ directory. Keep secrets out of notes. Mark an unavailable dependency BLOCKED, a substitute model SIMULATED and a successful demonstration PASS. The [final assessment](CURRICULUM.md#final-assessment) requires live mitigation and recovery.

| Weeks | Included | Work you complete |
| --- | --- | --- |
| 01–04 | C reference programs, fixtures, Dockerfile and Kubernetes manifests | Implement and test your checker, trace shutdown, verify storage and isolate network faults. |
| 05–08 | Placement model, local observer, Prometheus rules, provider-free Terraform and release fixtures | Build a Helm chart and dashboard, rehearse recovery and validate a release. AWS deployment and hosted approvals remain separate from the local simulations. |
| 09–12 | Go 1.22+ HTTP probe, SQLite replay, PostgreSQL reconciliation, capacity model and incident scenario | Extend the worker pool, run a live restore, exercise the Kubernetes pipeline and complete the two-fault drill. |

## Maintain the two editions

Edit the chapter text in lessons/, lab commands in homelabs/, curriculum in course/weeks.json assignments in course/days.json and the three-repository map in course/tracks.json. The setup and first-month assessment live in course/. Use course/links.json for sibling targets and pinned revisions. Update line numbers when refreshing HTML anchors. The layout, stylesheet and tracker are in assets/. The standard-library builder writes both editions and the study plan. Commit all three generated files with their sources.

```bash
make build
make verify
make siblings  # with all three sibling checkouts
make go-test
make race      # on a supported target with cgo
```

The local Fieldnotes stylesheet comes from the Linux course. The browser reader runs offline. Remote references and image downloads require network access.
