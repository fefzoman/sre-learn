# SRE for data platforms

**What to study today: [Day 1 · Who starts the process?](CURRICULUM.md#day-1)** · [Browser reader](index.html#day-1) · [Lab setup](CURRICULUM.md#setup)

A buyer needs one correct inventory report every ten minutes. A worker can
exit successfully while the buyer sees a duplicate or an old interval. Follow
that discrepancy from a C process to a Pod, a cloud design, a release gate and
an incident review.

Open the local **index.html** for resume, keyboard navigation and backups, or
use **[CURRICULUM.md](CURRICULUM.md)** without JavaScript. This is one schedule:
12 weeks, 72 study days, 216 two-hour blocks, 432 hours. Monday–Thursday mix
three subjects; Friday integrates; Saturday is lab, independent assessment and
review. Sunday is free. Each block links to an excerpt or local starting point
and tells you what to save. Extensions are optional.

## First exact task

From the repository root, predict which of good, short and duplicate will exit
zero. Then run the commands below. Save all three statuses and identify the
report that an exit-only monitor would misclassify.

```bash
make -C homelabs/foundations bin/count
for name in good short duplicate; do
    homelabs/foundations/bin/count < "homelabs/foundations/data/$name.txt"
    printf '%s exit=%s\n' "$name" "$?"
done
```

Study the [opening decision](CURRICULUM.md#week-01-theory), then continue with
the three Day 1 blocks. The checked-in C and Python labs do not require sibling
repos. Follow the [profile setup](CURRICULUM.md#setup) and
[kit notes](homelabs/foundations/README.md) before Docker and Kubernetes work.
Use only owned disposable profiles and databases; no cloud charges, shared
clusters or real pages. AWS, approval and incident controller exercises are
simulations. Do not classify a blocked live exercise as verified.

## Evidence and progress

Keep one record under **Progress**; export JSON before moving the checkout.
The browser validates import and asks before replacing data. Legacy weekly and
foundations JSON update only their original scope. Day URLs and block positions
are unchanged; old checkmarks and notes are historical, not proof of new tasks.
Use [foundations.html](foundations.html) at the original location to export an
older workbook if browser storage is isolated.

Save sanitized records under ignored `local-evidence/`. Use the
[evidence](templates/evidence.csv), [release](templates/release.md) and
[incident](templates/incident.md) templates. The [shared v1 fixture](homelabs/operations/fixtures/README.md)
is the control for delivery, observer and replay work.
## Set up sibling lesson links

The reader starts with pinned GitHub source links. For rendered lessons, put
the sibling repos beside `sre-learn/` using the published names in the
[sibling audit](course/SIBLINGS.md), including `c-learn/` and
`perfomance-learn/`. Open `index.html` from disk and choose **Progress →
Local lessons**. If you have `C-lern/` or `performance-learn/` instead,
enable the matching folder override for the session. Canonical names need
no override. File URLs navigate directly; the reader does not probe folders
or ask for cross-file permissions.

If a sibling is absent, use the linked offline command sheet for that excerpt,
switch back to GitHub source, or choose **Offline practice** to send all excerpt
links to the local setup. No sibling is required for the checked-in labs.

## Maintain and verify

Edit `course/{weeks,days,links}.json`, `lessons/`, `homelabs/` and the reader
sources in `assets/`. One builder produces the HTML and Markdown editions.

```bash
make build
make verify
make observer-test
make siblings
```

Use a Linux VM with Python 3.10+, Make, a C17 compiler, and loopback networking
for the complete foundations suite. Terraform is provider-free in this repo.
PostgreSQL, Docker and Kubernetes are needed only for their live exercises.
The old Go source is historical; the active route has no Go dependency.
