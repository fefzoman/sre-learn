# Month one • Linux, C and Kubernetes

Open [the foundations guide](../../foundations.html). It includes the repository review, 24 study days, the four lab command sheets and the final assessment. Expand each green lab section for the actual commands. To read the lesson pages in a browser, keep the sre-learn directory beside your linux, c-learn and k8s-learn directories and select **Local lessons**. GitHub source links point at the reviewed commits. The three original repositories are separate.

## Start on Linux

Run commands from the homelabs/foundations directory. Use a C17 compiler, Make and Python 3. No Python packages are needed for these tests.

~~~bash
make bin/count
./bin/count < data/duplicate.txt
echo "$?"
~~~

The count program accepts a duplicate. Write your own solution before reading src/check.c. Use one optional file argument and otherwise read stdin. Return 0 on exact membership, 1 on invalid content and 2 on an unreadable path or I/O failure. Print both “duplicate 102” and “missing 103” on stderr for the duplicate example. See the week 2 grammar in the guide.

~~~bash
python3 tests/verify.py ./my-check
make test
~~~

The first command tests your own executable. The second builds the references, runs the checker tests, exercises the count program, uses a temporary loopback socket and signals one child process in a temporary directory. Run it on Linux. The harness treats the absence of the final newline as valid for a complete last ID.

## Companion files

| Week | Files | Purpose |
|---|---|---|
| 1 | src/count.c and k8s/01-* | Observe successful and failed Jobs and a retry. |
| 2 | src/check.c, tests/verify.py and k8s/02-check.yaml | Match IDs and separate a permission error from invalid data. |
| 3 | src/worker.c, src/pressure.c and k8s/03-* | Isolate graceful termination, allocation and fixed CPU work. |
| 4 | src/tcp.c and k8s/04-* | Separate name resolution, TCP, HTTP and checked content. |

Use a fresh temporary working directory for any manual worker run. The worker writes result.tmp and replaces result.txt. The pressure program is bounded to a 32 MiB memory experiment or a finite CPU loop. Run the low-memory case only inside its limited lab Job. The TCP probe checks one supplied lab endpoint and must be wrapped with a timeout. A successful connection does not inspect HTTP.

## Lab boundaries

The container image builds the included reference programs. To test your own implementation, substitute it in a scratch copy of src/check.c, rebuild with a fresh tag, and update your working YAML to use that tag. Keep Docker build inputs limited to the supplied code and synthetic data. Use the local profiles and fresh namespaces specified in the guide. Run one manifest at a time. Never apply the entire k8s directory. Negative cases are intentional. A completed Job needs a new name for another run.

Save sanitized results in evidence.csv or the HTML tracker. Export a JSON backup before moving the guide. Never commit private credentials, raw logs, kubeconfig or cluster backups. Check your study context and storage reclaim policy before cleaning up disposable resources.
