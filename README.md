# SRE for data platforms

Open **[index.html](index.html)** from your local checkout and choose **What to study today**. The browser reader contains the full study path, setup, theory, daily work, lab commands, assessments, incident brief and evidence templates. GitHub’s file view shows source code. Open the downloaded file in a browser to study.

## Start and resume

- [Prepare the lab](index.html#setup) and [start Day 1](index.html#day-1). The schedule covers 12 weeks, 72 days and 216 two-hour blocks.
- Put the ten subject repositories beside this checkout. Their folder names appear in the [integration notes](course/SIBLINGS.md). Local HTML lessons open by default.
- In **Progress**, choose the folder overrides if your C or Performance checkouts use the older names. Choose **Offline practice** to use just the included labs when a subject repository is absent.
- Export a JSON backup before moving the checkout or switching browsers. Importing an older backup preserves notes and completion records. The [legacy workbook](foundations.html) remains available for exporting earlier progress.

## Lab environment

Use a Linux VM with Bash, Python 3.10+, Make, a C17 compiler and loopback networking for the foundations suite. The setup section explains optional Docker, Kubernetes, PostgreSQL and Terraform exercises. Use only disposable local resources. Keep sanitized evidence in ignored `local-evidence/` and keep credentials out of notes.

## Maintain the reader

Edit `course/{weeks,days,links}.json`, the HTML fragments in `lessons/` and `homelabs/`, or the reader assets. Rebuild the existing `index.html` and verify the result.

```bash
make build
make verify
make observer-test
make siblings
```

The last command checks sibling checkouts with the pinned commits available in their Git histories. Each study link targets rendered HTML. Source positions remain in the link metadata for verification. Lab inputs such as C sources and YAML are available as downloads.
