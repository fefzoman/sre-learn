# Site reliability engineering for a data service

**[What to study today](#day-1)** · [First SRE decision](#week-01-theory)

A buyer needs a correct report every ten minutes. Start with the service promise. End by leading a timed incident and proving the data is safe again.

Read each lesson, answer its question, then use the six-day plan and lab together. Open the downloaded **index.html** for checkboxes, daily notes and local lesson links. Both editions use the same material. [Setup and requirements](README.md) · [Lab profiles](#setup)

**Part 1 · Define reliability** — Identify a consumer, measure delivery and agree on acceptable risk.

- [01 · Service ownership and reliability](#week-01)
- [02 · Service level indicators and data correctness](#week-02)
- [03 · Service objectives, error budgets and deadlines](#week-03)

**Part 2 · Detect and diagnose** — Trace a failure, find the capacity limit and decide when to page.

- [04 · Observability and fault isolation](#week-04)
- [05 · Capacity planning and failure domains](#week-05)
- [06 · Alert design and error-budget burn](#week-06)

**Part 3 · Contain failures** — Plan for lost dependencies, unsafe changes and runaway retries.

- [07 · Dependency design and disaster recovery](#week-07)
- [08 · Release engineering and canary analysis](#week-08)
- [09 · Deadlines, backpressure and retries](#week-09)

**Part 4 · Recover and operate** — Restore trustworthy data, handle overload and lead an incident.

- [10 · Durable effects and verified restoration](#week-10)
- [11 · Overload, toil and operating policy](#week-11)
- [12 · Incident command and blameless review](#week-12)

<a id="setup"></a>

## Prepare your lab

<p><b>Offline first.</b> Start with the linked SRE decision and command sheet, using the checked-in C, Python, data and SQL. If a sibling is missing, apply the excerpt goal to the same service with the local control, and label the result SIMULATED or BLOCKED where mechanics were not exercised.</p>

<p>For rendered excerpts, keep sibling checkouts beside this repository using their GitHub names, including <code>c-learn</code> and <code>perfomance-learn</code>. In Progress, select Local lessons. If your folders are named <code>C-lern</code> or <code>performance-learn</code>, enable the matching override for this session. Local links navigate directly, so missing folders cannot be detected from a file URL. Use GitHub source for missing siblings or select Offline practice to route excerpt links here. No lab requires downloading a course first.</p>

<p>Work on your Linux VM as an ordinary user. Use Bash, a C17 compiler, Make, Python 3, GDB, strace, curl, procps, iproute2 and a Docker-capable Minikube setup. Run the course commands from their own repositories, or from the lesson folder for a sibling YAML file. Start each chapter in <code>sre-learn/</code>. Switch to <code>homelabs/foundations/</code> only for the kit commands. The reference programs are separate from your own work. Read the tests first and attempt each change before opening its reference.</p>

<p>Use <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/index.html#L281">Kubernetes lab setup</a> for the dedicated study profiles. Verify these names belong to disposable study clusters. Start one profile at a time. All kit commands use explicit contexts. Never paste a kubeconfig, credentials or sensitive logs into study notes.</p>

```bash
# Day 1. Use this for a new, dedicated core profile.
minikube start -p core --driver=docker --container-runtime=containerd --cni=calico
kubectl --context=core get nodes -o wide
kubectl --context=core get pods -A
# On a later visit to an existing profile, use: minikube start -p core
```

<p>Week 2 switches to <code>fleet</code> for CSI storage. Week 3 starts with <code>core</code> for rollouts and returns to <code>fleet</code> for limits. Week 4 stays on <code>fleet</code>. The handbook reserves a clean multi-node profile for lesson 06. Keep your CSI profile intact. Use a separate disposable profile such as <code>fleet-drain</code> for the later drain lab, substituting its context consistently.</p>

<p><b>Evidence rule.</b> Save a prediction, exact command, observed output, causal explanation, recovery check and timestamp. Use PASS, FAIL, BLOCKED or SIMULATED. Check a block only when its requested evidence exists. A missing dependency is a learning gap to revisit.</p>

<a id="offline"></a>

<section id="optional">
### Optional full courses

<p>These full paths and 17 extensions do not count toward progress.</p>

<ul><li><a href="https://github.com/fefzoman/linux/tree/ca536db95bbcd011d5d1ea53d417cf435885128c">linux</a></li><li><a href="https://github.com/fefzoman/c-learn/tree/551fb65622644b5a888488e3d5cab3757e185a85">c-learn</a></li><li><a href="https://github.com/fefzoman/k8s-learn/tree/e65ac7f3aaef21a32b3e601b19d7d76113848fab">k8s-learn</a></li><li><a href="https://github.com/fefzoman/docker-learn/tree/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd">docker-learn</a>: <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L385">DK09 · Platform and ABI</a></li><li><a href="https://github.com/fefzoman/observability-learn/tree/901f3ee7764d0746d147f593fd46f3a5b9fff708">observability-learn</a>: <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L436">OBS10 · Elastic Stack</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L577">OBS14 · Jaeger and Tempo</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L660">OBS16 · Application and database signals</a></li><li><a href="https://github.com/fefzoman/terraform-learn/tree/026ef9c3525487376e365376116980384ea3e178">terraform-learn</a>: <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L524">TF17 · Multi-account infrastructure</a></li><li><a href="https://github.com/fefzoman/aws-learn/tree/96c837c56d08fc3d60461b377325144c6cf49fe9">aws-learn</a>: <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L125">AWS03 · Organizations and accounts</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L221">AWS08 · EC2 and Auto Scaling</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L275">AWS11 · Lambda and events</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L316">AWS13 · SQS, SNS, EventBridge and MSK</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L414">AWS17 · Cross-account and hybrid networks</a></li><li><a href="https://github.com/fefzoman/cicd-learn/tree/402d62bcdfca219a6770b100f23cc5eb45cfc2d8">cicd-learn</a>: <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L227">CI08 · GitLab CI/CD</a></li><li><a href="https://github.com/fefzoman/distributed-systems-learn/tree/39d7eb45115579672472a5217430a0cf46b246e0">distributed-systems-learn</a>: <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L236">DS07 · Partitioning and sharding</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L258">DS08 · Quorums and consensus</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L279">DS09 · Raft and leader election</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L352">DS12 · 2PC and sagas</a></li><li><a href="https://github.com/fefzoman/perfomance-learn/tree/f3be3b223f951e069976797f421dd9822edf29f2">perfomance-learn</a>: <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L183">PERF07 · Cache locality</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L267">PERF11 · perf and eBPF</a></li></ul></section>

<a id="week-01"></a>

## 01 · Service ownership and reliability

**Who relies on the result, and where can you observe a broken promise?**

**This week’s result** · A service contract with a consumer, boundary, deadline and named owner.

<a id="week-01-theory"></a>

### Why does an engineering team need an SRE?

<p><strong>Decision:</strong> Keep the release closed until a buyer-equivalent read proves the right interval. Developer fixes the transform, platform owns the isolation/release mechanism, and the incident lead owns the communication and decision. If on-call repeats a four-minute manual check 15 times a week, that is one hour of toil weekly; a six-hour automation breaks even in six weeks only if it eliminates all checks without introducing false confidence.</p>

<p>The dashboard team could ask the scheduler team to guarantee starts, the platform team to guarantee running Pods, and the storage team to guarantee successful writes. Every team might meet its target on a morning when the dashboard shows yesterday’s figures. Each local promise leaves a gap at the handoff. Site reliability engineering applies software engineering to those gaps. The team defines the user outcome, measures it, operates the system when it fails and changes the design so the same failure demands less human work next time.</p>

<p>Start with one decision. A buyer uses the 08:00 report to place an order at 08:10. Missing stock leads to a larger order than intended. A stale number presented as fresh is worse than a clearly labeled delay. This gives the operator a useful policy before any deployment exists. Preserve the last verified report, display its original time, withhold the questionable replacement and tell the buyer which interval is affected.</p>

<p>DevOps emphasizes shared responsibility for building and running software. An SRE practice gives that collaboration operating rules. In this course, the developer owns a correct transformation, the platform engineer provides isolation and repeatable deployments, and the person on call protects delivery. You will rotate through all three roles. When shipping speed conflicts with reliability, the same service objective informs their decision.</p>

#### A responsibility map

<table><thead><tr><th>Boundary</th><th>What can be proved here</th><th>What can still go wrong</th></tr></thead><tbody>
<tr><td>Scheduler</td><td>An attempt was requested for 08:00</td><td>No worker accepted it</td></tr>
<tr><td>Worker</td><td>The program finished and wrote a file</td><td>A row was duplicated</td></tr>
<tr><td>Publisher</td><td>The output is visible at the new path</td><td>A cache still serves the old file</td></tr>
<tr><td>Consumer</td><td>The requested interval is readable and correct</td><td>The measurement may have arrived after the decision</td></tr>
</tbody></table>

<p>The service owner is accountable for investigating the end-to-end symptom. Specialist teams still own the mechanisms they operate. An on-call engineer can pause unsafe publication without waiting for a database diagnosis. The same engineer should know when to ask a producer owner for a corrected manifest. Record those two authorities explicitly. A runbook that says “contact support” without a decision or trigger leaves ownership ambiguous.</p>

#### Reliability has a cost

<p>Imagine two improvements. A second replica saves 30 seconds of restarts each month. A validation step catches a weekly duplicate but adds four seconds to every delivery. If the normal delivery finishes at 08:03, the validation has plenty of slack. If it finishes at 08:09:58, the same check misses the deadline. Move validation earlier, or overlap it with ingestion. Measure the frequency and consequence of both failures before allocating engineering time.</p>

<p>A reliability objective is a decision about acceptable risk. A team pursuing perfect uptime while publishing corrupt records will optimize the wrong outcome. Start with the buyer’s last useful time and the consequence of a defect. Negotiate how many misses the consumer can tolerate. Ask separately which failures are unacceptable even once, for example publishing another customer’s data. These need independent controls even when the monthly objective passes.</p>

### Trace the three IDs through the worker

<p>A scheduler launches a process every ten minutes. Its log says “success” and the report contains three rows. A dashboard consumer asks why ID 103 is missing. Both observations can be true. An exit code only describes the contract implemented by that executable. Your first design task is to make the consumer’s promise precise enough to test independently.</p>

#### Draw the boundary

<p>The scheduler owns the intended interval. The producer owns the expected IDs. The worker owns the transformation. The reader owns the evidence that a complete result became visible. Put the observation at the reader and keep the expected schedule outside the worker. A stopped worker cannot report its own missed starts. If the schedule itself is unavailable, expose that uncertainty separately.</p>

<p>A service level indicator (SLI) is a measurement rule. An objective (SLO) is a target for that rule over a defined period. An agreement (SLA) states the terms and consequences promised to someone. Record these separately. An internal target can exist before anyone contracts for it.</p>

#### Work the example

<p>The 08:00 interval must be visible before 08:10 UTC with exactly 101, 102 and 103. At 08:04 the file contains 101, 102, 102. The process ran, wrote three lines and exited zero. Count and execution checks both pass. An independent set comparison catches missing 103, and a multiplicity check catches duplicate 102. A corrected publication at 08:11 repairs current content while the historical deadline remains missed.</p>

<p>Keep four timestamps for each test. Record scheduled start, attempt start, publication and first verified read. Differences isolate scheduling delay, processing time and visibility lag. Use a monotonic clock for a duration inside one process and aligned UTC timestamps for comparisons across hosts.</p>

#### Check your reasoning

<p>The reader sees the right records at 08:09. The scheduler recorded two failed attempts first. How many deliveries failed?</p>

<details class="solution"><summary>Compare your answer</summary><p>Zero for this interval if identity, visibility and content all meet the agreed contract. Keep the two failed attempts in a separate operational measure. They consumed capacity and may predict a future miss. Counting them in the delivery denominator would penalize an implementation detail.</p></details>

[Further reading](https://sre.google/sre-book/embracing-risk/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Start a service record**

Copy the objective template to your evidence folder. Fill in only the consumer, schedule owner, source, deadline and observation point. Leave the target blank. Run the line counter on the duplicate fixture. Attach the exit code and the buyer’s conflicting verdict. Use this pair to explain why you need a separate reader.

<a id="day-1"></a>

**Mon · Day 1 · Who starts the process?**

<a id="day-1-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="#week-01-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L115">DK01 · Hosts, VMs and containers</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L141">DK02 · Runtime architecture</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/01-linux-overview.html#L6">L01 · Before your first command</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html#L656">L05 · Exercise 1 — Identify the current shell a…</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<ul><li><strong>DK01</strong> · Draw macOS, the Linux VM, the engine host and the process. Verify the active Docker context and architecture before starting anything.</li><li><strong>DK02</strong> · Follow the CLI request through the daemon, containerd, shim and OCI runtime. Distinguish image specification from runtime configuration.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> None; record your initial prediction. <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Before opening the worked answer, predict which of good, short and duplicate exit zero in the Week 1 lab. Run the local count command on each, save all three statuses, then record uname -m, id and ps -o pid,ppid,tty,stat,comm -p 1,$$. Identify the engine host and draw the CLI-to-process path.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show a process tree for the VM and a separate one for the container. Distinguish a process ID, a container and a Pod UID. <a href="#day-1-block-2">Next action →</a></p>

<a id="day-1-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/00-getting-started.html#L7">C00 · Find your source and tools</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/01-model-and-tools.html#L26">C01 · Follow one execution from source to exit</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-1-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build the local count example first. Compile 00_first.c separately when available, predict its exit status and inspect a deliberate compile error in a scratch copy. Explain why running a previous binary does not prove the current build succeeded.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show a process tree for the VM and a separate one for the container. Distinguish a process ID, a container and a Pod UID. <a href="#day-1-block-3">Next action →</a></p>

<a id="day-1-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L173">DK03 · Isolation</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L209">DK04 · Container lifecycle</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/index.html#L281">K00 · Run your first lab</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/linux-and-containers/index.html#L142">K01 · A. Inspect the process and network</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/labs/README.md">Kubernetes · Lab tools</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<ul><li><strong>DK03</strong> · Compare process IDs, mount views, network namespaces and cgroup membership using ordinary inspection. Explain which kernel is shared.</li><li><strong>DK04</strong> · Create, start, inspect, exec, wait and remove a lab container. Distinguish an image error, a process failure and a clean exit.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-1-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Start core. Run assignment A in its own namespace. Contrast the process that kubectl exec starts with the sleep already running as PID 1. Save only PID, command, node and Pod UID. Use the sibling lab checklist to verify the selected profile.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show a process tree for the VM and a separate one for the container. Distinguish a process ID, a container and a Pod UID. <a href="#day-2">Next action →</a></p>

<a id="day-2"></a>

**Tue · Day 2 · Where do output and failures go?**

<a id="day-2-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/02-shell-and-text-tools.html#L179">L02 · Standard streams, redirects, pipes</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html#L712">L05 · Exercise 8 — See stdin, stdout, stderr an…</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-1">Day 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run shell labs 4–5. Compare &gt;all 2&gt;&amp;1 with 2&gt;&amp;1 &gt;out using a command that writes to both streams. Run false through cat with and without pipefail. Capture status immediately.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw descriptor destinations before and after each redirect. Show how a missing output file, an exit code and an image error differ. <a href="#day-2-block-2">Next action →</a></p>

<a id="day-2-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/02-numbers.html#L8">C02 · Size and Representation</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/03-expressions.html#L8">C03 · Functions and Values</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html#L31">C11 · EOF follows a read attempt</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-2-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Trace a function argument by value. Use only the EOF subsection of C11 as a preview. Build bin/count. Explain why getchar returns int and why an unterminated last record changes the count.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw descriptor destinations before and after each redirect. Show how a missing output file, an exit code and an image error differ. <a href="#day-2-block-3">Next action →</a></p>

<a id="day-2-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L236">DK05 · Images and writable layers</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/linux-and-containers/index.html#L153">K01 · B. Separate exit failure from image failure</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/api-and-reconciliation/index.html#L12">K02 · The API is a contract, not a shell on a m…</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<ul><li><strong>DK05</strong> · Predict what survives a stop, restart and recreation. Interpret image history, layers, copy-on-write and the build context.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-2-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Contrast a bad image reference with a command that starts and exits 7. Preserve one event and one termination record. Identify the case in which application logs cannot exist.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw descriptor destinations before and after each redirect. Show how a missing output file, an exit code and an image error differ. <a href="#day-3">Next action →</a></p>

<a id="day-3"></a>

**Wed · Day 3 · Does a new executable mean a new process?**

<a id="day-3-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html#L81">L05 · How Linux starts a process: fork, exec an…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/13-building-software.html#L5">L13 · Compile separately, then link</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-2">Day 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare a shell running a child with a shell invoking exec. Use a subshell so your terminal stays open. Trace fork or clone, execve and wait with strace -f on a command you own.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Annotate one process transition and one controller replacement. State exactly which identifiers changed and which remained stable. <a href="#day-3-block-2">Next action →</a></p>

<a id="day-3-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L278">DK06 · Dockerfile execution</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/04-objects-addresses.html#L8">C04 · What is an object?</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/05-pointers.html#L86">C05 · Swapping values versus redirecting pointers</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<ul><li><strong>DK06</strong> · Build the checker. Compare exec and shell forms, ENTRYPOINT, CMD, argument overrides, WORKDIR and USER.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-3-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build the 04 and 05 demos. Draw the pointer object and its target before and after *pa = *pb. Modify one function to update an output parameter. Use GDB to inspect addresses.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Annotate one process transition and one controller replacement. State exactly which identifiers changed and which remained stable. <a href="#day-3-block-3">Next action →</a></p>

<a id="day-3-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/api-and-reconciliation/index.html#L84">K02 · Describe what should stay true</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/api-and-reconciliation/index.html#L190">K02 · A. Follow a reconcile loop</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-3-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the guided Service fault in a fresh namespace. Follow ownerReferences from Pod to ReplicaSet to Deployment. Compare replacement of a managed Pod with deletion of an unmanaged Pod.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Annotate one process transition and one controller replacement. State exactly which identifiers changed and which remained stable. <a href="#day-4">Next action →</a></p>

<a id="day-4"></a>

**Thu · Day 4 · What is rebuilt and what is retried?**

<a id="day-4-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/13-building-software.html#L14">L13 · Lab — prove which files Make rebuilds</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html#L696">L05 · Exercise 6 — Exit codes and the previous …</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-3">Day 3 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the Make rebuild experiment. Predict which object changes after touching a header versus a source file. Capture $? before you print any other result.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Sketch the chain from a header to an executable, image, Pod and Job. Mark where a build error and a failed input are detected. <a href="#day-4-block-2">Next action →</a></p>

<a id="day-4-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/06-arrays.html#L50">C06 · Function Parameters and Length</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/07-lifetime.html#L8">C07 · Three Different Questions</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/12-compilation-units.html#L39">C12 · Trace the Contract Across Three Files</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-4-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Work through array length and object lifetime before a focused header exercise. Run make stages. Find main.i, main.s and counter.o. Explain why a prototype cannot provide the linker with a definition.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Sketch the chain from a header to an executable, image, Pod and Job. Mark where a build error and a failed input are detected. <a href="#day-4-block-3">Next action →</a></p>

<a id="day-4-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L12">K03 · From bound Pod to serving process</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html#L17">K05 · A batch has attempts, not just a process</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-4-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare a finite Job with a Deployment. Use only K05’s Job section. Predict the container exit, Pod phase and Job condition for one rejected input with restartPolicy Never and backoffLimit 0.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Sketch the chain from a header to an executable, image, Pod and Job. Mark where a build error and a failed input are detected. <a href="#day-5">Next action →</a></p>

<a id="day-5"></a>

**Fri · Day 5 · Run the same input twice**

<a id="day-5-block-1"></a>

**Block 1 · Lab 1 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/11_io.c">11_io.c</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/Makefile">Makefile</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-4">Day 4 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> From the kit, run make bin/count. Feed good, short and duplicate files through stdin. Save stdout, stderr and exit status. Reproduce the count in your own C function before reading the reference.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a six-row matrix covering three local cases and three cluster cases, plus a separate retry record. <a href="#day-5-block-2">Next action →</a></p>

<a id="day-5-block-2"></a>

**Block 2 · Lab 2 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/linux-and-containers/index.html#L52">K01 · From image to running nginx</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html#L17">K05 · A batch has attempts, not just a process</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-5-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build the kit image in core. Create a fresh m1-w1 namespace and run 01-count.yaml. Wait for termination. Compare each Pod with the local run. Inspect image, command and input path if outcomes differ.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a six-row matrix covering three local cases and three cluster cases, plus a separate retry record. <a href="#day-5-block-3">Next action →</a></p>

<a id="day-5-block-3"></a>

**Block 3 · Lab 3 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html#L17">K05 · A batch has attempts, not just a process</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L94">L17 · Shell: predict data flow and failure repo…</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-5-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run 01-retry.yaml. Collect all Pods for count-retry, even the failed attempts. Compare attempt count with distinct input count. Explain why a retry cannot create ID 103.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a six-row matrix covering three local cases and three cluster cases, plus a separate retry record. <a href="#day-6">Next action →</a></p>

<a id="day-6"></a>

**Sat · Day 6 · Prove which result you can trust**

<a id="day-6-block-1"></a>

**Block 1 · Finish the lab · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L128">L17 · Lab — preserve the last good report</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/11_io.c">11_io.c</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-5">Day 5 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the staged-publication exercise in its disposable workspace. Compare a zero shell status with an empty output. List what the publisher should validate before replacing the last good file.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when you can explain why all three cases can be observed correctly and one still violates the intended contract. Record what must change next week. <a href="#day-6-block-2">Next action →</a></p>

<a id="day-6-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html#L12">K16 · Turn symptoms into hypotheses</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html#L188">K05 · Assessment criteria</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-6-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Timed test, 20 minutes. Choose an earlier failed Job without opening its YAML. Derive the actual cause from state, logs and the input. Use the remaining time to reproduce it with different data.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when you can explain why all three cases can be observed correctly and one still violates the intended contract. Record what must change next week. <a href="#day-6-block-3">Next action →</a></p>

<a id="day-6-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/project/main.c">main.c</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">README.md</a> · <a href="#week-01-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-6-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run build/18_numbers 101 102 102. Explain why its successful sorted output is correct for that utility. Write a different requirement for your checker, then compare record IDs with the capstone’s batch ID.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when you can explain why all three cases can be observed correctly and one still violates the intended contract. Record what must change next week. <a href="#week-01-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html">L05 · linux processes</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/03-expressions.html">C03 · expressions</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05 · batch and node workloads</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/labs/README.md">Kubernetes · Lab tools</a>

<a id="week-01-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Predict exit statuses for good, short and duplicate inputs. Compile the starter. Write one sentence that would make the original implementation correct, then rewrite it to match the downstream reader.</p>

```bash
make -C homelabs/foundations bin/count
for f in homelabs/foundations/data/*.txt; do
  homelabs/foundations/bin/count < "$f"
  printf '%s exit=%s\n' "$f" "$?"
done
```

### Evidence and interpretation

<p>The duplicate fixture passes the line count and violates membership. Run the first cluster lab below to compare process, container and Job statuses. Keep a separate result for each layer. Your decision record must identify who supplies the expected IDs.</p>

#### Commands and expected results · Process to Pod

<p>In a fresh terminal start at the repository root. The following commands use the kit directory. Complete the profile checks in the course setup first.</p>

```bash
cd homelabs/foundations
```

<p>From the kit directory run the count exercise. Expect two successes and one failure. Capture the status immediately. Compare the last input with the expected IDs. Learn the distinction before fixing the program.</p>

```bash
make bin/count
for name in good short duplicate; do
    ./bin/count < "data/$name.txt"
    printf '%s exit=%s\n' "$name" "$?"
done
# Run once in a fresh lab namespace. Stop on any setup error.
minikube -p core image build -t month-one:v1 .
kubectl --context=core create namespace m1-w1
kubectl --context=core -n m1-w1 apply -f k8s/01-count.yaml
kubectl --context=core -n m1-w1 apply -f k8s/01-retry.yaml
kubectl --context=core -n m1-w1 get jobs,pods
kubectl --context=core -n m1-w1 get pods -l job-name=count-retry -o name
kubectl --context=core -n m1-w1 logs -l job-name=count-retry --prefix=true
kubectl --context=core -n m1-w1 get pods -o custom-columns='NAME:.metadata.name,PHASE:.status.phase,EXIT:.status.containerStatuses[0].state.terminated.exitCode'
```

<p>Check again after Jobs settle. The expected baseline is 0, 1, 0. A retry is another attempt on the same input. If a container never starts, inspect events and image availability first. A build, image pull or scheduling failure has no application exit code. Keep each attempt’s evidence. For subsequent image revisions use a fresh tag and match it in your working YAML.</p>

<a id="week-01-pass"></a>

### Assessment

Write one sentence identifying who depends on this service, what they can observe and when. Show a counterexample where the process succeeds and the service fails. Assign a mitigation owner.

An output can look complete yet represent the wrong interval. Next, turn this contract into a measurable rule.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-02)

<a id="week-02"></a>

## 02 · Service level indicators and data correctness

**How can a worker improve its own success rate while users receive fewer usable batches?**

**This week’s result** · A six-window ledger with a reproducible denominator and explicit verdicts.

<a id="week-02-theory"></a>

### Choose the unit before writing the query

<p><strong>Decision:</strong> Publish only after checking bytes and identity, then verify again from the reader. On the local filesystem, write the temporary file beside its final name, sync the file before rename, and sync directory metadata after rename where supported. Crash recovery must test the actual filesystem and mount: visibility after rename and survival after power loss are different claims.</p>

<p>An API request, a worker attempt and a scheduled delivery are three different populations. For this service choose one opportunity per source per UTC interval. Construct the expected keys from the schedule first. Join observations onto that list. An inner join silently removes missing results. A left join preserves them, but counting joined rows directly can still inflate the denominator when there are several attempts. Reduce evidence to one decision per key before aggregating.</p>

<p>An indicator specification explains what counts as good. An implementation explains which table, probe or log represents that rule. Changing a storage engine should leave the specification intact. Test the implementation with a known ledger every time the collection path changes.</p>

#### Work one hour by hand

<table><thead><tr><th>Start UTC</th><th>Reader evidence</th><th>Verdict</th></tr></thead><tbody>
<tr><td>08:00</td><td>Exactly the expected records at 08:03</td><td>Good</td></tr>
<tr><td>08:10</td><td>Two failed attempts, one correct publication at 08:18</td><td>Good</td></tr>
<tr><td>08:20</td><td>One ID repeated at 08:21</td><td>Invalid</td></tr>
<tr><td>08:30</td><td>Correct at exactly 08:40</td><td>Late under an exclusive deadline</td></tr>
<tr><td>08:40</td><td>Healthy observer, no publication</td><td>Missing</td></tr>
<tr><td>08:50</td><td>Correct at 08:55</td><td>Good</td></tr>
</tbody></table>

<p>Three of six intervals meet the contract. Three of five observed publications meet it. The second fraction is higher because it excludes the absent delivery. Changing the deadline from strictly before to at or before changes another verdict. Record the choice and its timezone in the specification. A retrospective change made only after seeing the misses makes comparisons unreliable.</p>

<p>The executable six-window fixture deliberately has a different fourth row. Its correct output arrives early. Predict how this changes the numerator, run the ledger, then move that time to the boundary. The fixture evaluates supplied timestamps. A live implementation also needs evidence that no earlier version was exposed to readers.</p>

#### Silence is ambiguous

<p>An observer outage can hide a successful publication. Distinguish a missing output with healthy coverage from an interval whose evidence is unavailable. If the 08:40 observer failed, the known outcomes would be three good, two bad and one unknown. Report coverage of 5/6 and a possible success range from 3/6 to 4/6. Decide in advance whether unknowns consume budget provisionally. Keep a reconciliation trail when late evidence resolves them. A missing measurement must never silently improve the score.</p>

<p>A per-window indicator weights each opportunity equally. A per-record indicator emphasizes large batches. One missed delivery of ten records and one successful delivery of 990 records gives 50% by window and 99% by record. Both are arithmetically correct. The appropriate primary measure depends on whether the user needs a complete file or values each record independently.</p>

### Protect the properties the indicator assumes

<p>A consumer can read the same data twice, read half of a file, or read a valid file from yesterday. Each problem calls for a different invariant. Define identity, visibility and freshness before writing a recovery script.</p>

#### Three guarantees

<p><strong>Identity</strong> belongs to the logical operation. A useful batch key is the source and scheduled UTC interval. A retry gets a new attempt identifier and retains that key. Store enough of the normalized payload to recognize a conflicting repeat. Ignoring every duplicate key would conceal changed amounts.</p>

<p><strong>Visibility</strong> describes what readers may observe. For the local file exercise, write a complete temporary file in the destination directory, check all errors and rename after validation. A fresh open sees the old or new name target. A reader holding a descriptor can still read the old inode. Atomic name replacement alone makes no guarantee about persistence after power loss. Durable writes and metadata recovery need explicit design and testing.</p>

<p><strong>Freshness</strong> compares the scheduled interval with the published identity. A report can contain exactly the expected three IDs and still be stale. The small checker tests content only. Add interval identity to the ledger before reporting a delivery SLI.</p>

#### Decide what to automate

<p>An operator spends 12 minutes repeating a recovery eight times each week. A testable replay tool costs six hours to build and 15 minutes each week to maintain. Net time saved is 81 minutes a week. The simple break-even is 360 / 81, about 4.4 weeks. Include the risk of automating a dangerous action. Start with a dry run listing eligible keys, refuse conflicting payloads and bound the number of retries. Routine manual work that scales with volume is a useful toil candidate.</p>

#### Check your reasoning

<p>The only file visible by 08:10 contains the expected three IDs but the interval field says 07:50. What do you count?</p>

<details class="solution"><summary>Compare your answer</summary><p>The 08:00 key has no valid delivery. Identify the stale publication as diagnostic evidence. Check the producer key, publisher and cache. Do not award two successes to the prior interval. An ID-only program cannot answer this question without independent interval metadata.</p></details>

[Further reading](https://sre.google/workbook/implementing-slos/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Turn the contract into a ledger**

Take the promise from week 1 and write the six expected keys before you run the fixture. For each key, record publication time, content verdict, coverage and final outcome. Change only the fourth timestamp in the lab. Attach the two numerators and explain why both denominators remain six.

<a id="day-7"></a>

**Mon · Day 7 · Can two readers see different files?**

<a id="day-7-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="#week-02-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L306">DK07 · BuildKit and cache</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/03-filesystems.html#L127">L03 · Inode vs file descriptor</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/03-filesystems.html#L399">L03 · Deep dive: Linux directories, directory e…</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<ul><li><strong>DK07</strong> · Predict invalidation after a source edit. Compare COPY order, .dockerignore and cache mounts. Keep credentials out of build inputs and image layers.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-6">Day 6 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> In a temporary directory hold a file open with exec 3&lt;file, then rename a different file over the path. Compare stat on the name and stat -L on /proc/$$/fd/3. Read both and close descriptor 3.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why reading the shared file does not prove nginx served it. Retain one filesystem observation and one independent HTTP result. <a href="#day-7-block-2">Next action →</a></p>

<a id="day-7-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L347">DK08 · Multi-stage builds</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/06-arrays.html#L8">C06 · An Array is an Object</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/07-lifetime.html#L68">C07 · How to check the returned pointer</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/08-allocation.html#L8">C08 · Memory Allocation Contract</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<ul><li><strong>DK08</strong> · Separate compiler and runtime. Demonstrate what breaks when the loader or a required library is absent. Compare image contents.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-7-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Draw an array, a pointer into it and the scope in which each remains valid. Show why returning a pointer to an automatic array is invalid. Compare fixed capacity with dynamic ownership.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why reading the shared file does not prove nginx served it. Retain one filesystem observation and one independent HTTP result. <a href="#day-7-block-3">Next action →</a></p>

<a id="day-7-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L436">DK10 · Storage</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L155">K03 · A. Build a shared-volume startup dependency</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/site.yaml">site.yaml</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<ul><li><strong>DK10</strong> · Replace a container with the same named volume. Compare a bind mount, tmpfs and writable layer. Show how a mount can obscure an image file.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-7-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> In core run the provided site.yaml. Compare seed completion, reader logs and an explicit HTTP request from reader. In a new Pod, fail the init container and describe how far startup proceeds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why reading the shared file does not prove nginx served it. Retain one filesystem observation and one independent HTTP result. <a href="#day-8">Next action →</a></p>

<a id="day-8"></a>

**Tue · Day 8 · Who is allowed to open the input?**

<a id="day-8-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L462">DK11 · Identity and permissions</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/06-users-groups-permissions.html#L532">L06 · Exercise 3 — Prepare your isolated labora…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/06-users-groups-permissions.html#L553">L06 · Exercise 5 — Test denied file reads</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<ul><li><strong>DK11</strong> · Compare host and container ownership, UID/GID, read-only mounts and a denied write. Verify a non-root fix.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-7">Day 7 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> As a normal user complete exercises 3–6 in a private directory. Distinguish file read from directory search. Inspect namei -l, id and stat before changing permissions.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show an unchanged environment variable and an updated file, or a measured timeout. Explain why changing a ConfigMap cannot repair a denied directory traversal. <a href="#day-8-block-2">Next action →</a></p>

<a id="day-8-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/09-strings.html#L22">C09 · Library contracts</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/10-struct-layout.html#L8">C10 · Structures and Copying</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-8-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Model three expected IDs and occurrence counts. Compare bytes, array capacity and strlen. Predict the outcome for a blank record, a plus sign and an embedded NUL. Write an explicit text grammar.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show an unchanged environment variable and an updated file, or a measured timeout. Explain why changing a ConfigMap cannot repair a denied directory traversal. <a href="#day-8-block-3">Next action →</a></p>

<a id="day-8-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L164">K03 · B. Measure two configuration paths</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/linux-and-pod-security/index.html#L53">K20 · Build a small working workload</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-8-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the K03 mode change with the same UID and sample MODE versus /settings/mode. Read only the K20 non-root manifest. Apply its identity concept in core rather than starting the ops profile.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show an unchanged environment variable and an updated file, or a measured timeout. Explain why changing a ConfigMap cannot repair a denied directory traversal. <a href="#day-9">Next action →</a></p>

<a id="day-9"></a>

**Wed · Day 9 · What counts as a valid record?**

<a id="day-9-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/14-linux-file-io-in-c.html#L16">L14 · Lab — copy a byte stream without dropping…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/02-shell-and-text-tools.html#L414">L02 · Shell scripts are programs composed of co…</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-8">Day 8 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compile L14’s byte copier. Compare input and output using cmp. Close only its output descriptor and record the error. Write a shell loop that preserves the exit code of each check.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove invalid data and unreadable data produce distinct outcomes. Keep your own checker separate from the existing number utility. <a href="#day-9-block-2">Next action →</a></p>

<a id="day-9-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html#L35">C11 · Parse rather than converting silently</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/project/parse.c">parse.c</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/18-project.html#L91">C18 · Design the file-input extension on paper …</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29 · Record validation</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-9-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare parse_int accepting signed or spaced values with exact three-byte IDs. Write a checker that reads stdin or one file and diagnoses both repeated and missing IDs. Use C29 to test a malformed record. Keep the exact three-ID grammar for the SRE checker.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove invalid data and unreadable data produce distinct outcomes. Keep your own checker separate from the existing number utility. <a href="#day-9-block-3">Next action →</a></p>

<a id="day-9-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L43">K03 · Configuration crosses a boundary before i…</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/linux-and-pod-security/index.html#L91">K20 · Read the running process, not just the ma…</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-9-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run 02-check.yaml in a new core namespace. Compare good, short, duplicate and unreadable inputs. The ConfigMap volumes use decimal 292 and 256 for octal 0444 and 0400. Verify effective user and actual exit codes.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove invalid data and unreadable data produce distinct outcomes. Keep your own checker separate from the existing number utility. <a href="#day-10">Next action →</a></p>

<a id="day-10"></a>

**Thu · Day 10 · What survives a replacement?**

<a id="day-10-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/03-filesystems.html#L322">L03 · Inspect mounts and capacity</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/08-storage-and-devices.html#L5">L08 · Identify the device before touching it</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-9">Day 9 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use findmnt, df -h and df -i. Explain which filesystem backs a chosen path and why free blocks and free inodes answer different questions. Skip disk provisioning.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Predict what survives if only the process restarts, then if the Pod is replaced while the claim remains. <a href="#day-10-block-2">Next action →</a></p>

<a id="day-10-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html#L31">C11 · EOF follows a read attempt</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/project/test_project.c">test_project.c</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/18-project.html#L85">C18 · Checks and their limits</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-10-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the kit’s 13 cases against your program. Add a test that distinguishes an empty input from a missing path. Explain which cases the repository’s existing project tests intentionally allow.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Predict what survives if only the process restarts, then if the Pod is replaced while the claim remains. <a href="#day-10-block-3">Next action →</a></p>

<a id="day-10-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L12">K12 · Separate a filesystem view from the data …</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L178">K12 · A. Compare two replacement paths</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/volumes.yaml">volumes.yaml</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-10-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Stop core. Start fleet and enable CSI hostpath. Verify the StorageClass. Apply both documents in volumes.yaml and run the first half of K12 A. Save Pod UID, PVC UID, PV name and marker checksums.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Predict what survives if only the process restarts, then if the Pod is replaced while the claim remains. <a href="#day-11">Next action →</a></p>

<a id="day-11"></a>

**Fri · Day 11 · Break access and storage separately**

<a id="day-11-block-1"></a>

**Block 1 · Lab 1 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L178">K12 · A. Compare two replacement paths</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/volumes.yaml">volumes.yaml</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-10">Day 10 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Finish K12 A. Replace only the marker Pod and verify /durable/id versus /scratch/id. Use a separate dummy claim for a nonexistent class. Leave the original claim intact.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Submit the UID, restart count and marker state for both experiments. Identify the boundary between atomic replacement and durability. <a href="#day-11-block-2">Next action →</a></p>

<a id="day-11-block-2"></a>

**Block 2 · Lab 2 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L12">K03 · From bound Pod to serving process</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L148">K12 · Find the handoff that failed</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-11-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> In a scratch copy use a new Pod name and an emptyDir only. Choose restartPolicy OnFailure. On the first start write /scratch/once then exit 7. On the next, find the marker and sleep. Compare UID and restart count.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Submit the UID, restart count and marker state for both experiments. Identify the boundary between atomic replacement and durability. <a href="#day-11-block-3">Next action →</a></p>

<a id="day-11-block-3"></a>

**Block 3 · Lab 3 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L128">L17 · Lab — preserve the last good report</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/18-project.html#L100">C18 · Extend the project</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-11-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Publish only complete checks to a staged file in the destination directory. Run a bad batch after a good one. Verify the published file is unchanged and the input failure is visible separately.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Submit the UID, restart count and marker state for both experiments. Identify the boundary between atomic replacement and durability. <a href="#day-12">Next action →</a></p>

<a id="day-12"></a>

**Sat · Day 12 · Reconcile the evidence**

<a id="day-12-block-1"></a>

**Block 1 · Finish the lab · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/project/parse.c">parse.c</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/project/test_project.c">test_project.c</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-11">Day 11 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the checker with reordered IDs, no final newline, a duplicate, a long record and an unreadable path. Compare the written grammar, test expectations and observed output. Repair one failing edge case.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass with all checker cases, evidence for both storage boundaries and two different failure classes. Keep partial K12 work marked partial. <a href="#day-12-block-2">Next action →</a></p>

<a id="day-12-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/06-users-groups-permissions.html#L591">L06 · Exercise 10 — Diagnose access using the f…</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L184">K12 · Assessment criteria</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-12-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Timed test, 35 minutes. Diagnose a denied read and an unbound dummy claim. Identify the first failing operation in each. Preserve evidence before repair and rerun the baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass with all checker cases, evidence for both storage boundaries and two different failure classes. Keep partial K12 work marked partial. <a href="#day-12-block-3">Next action →</a></p>

<a id="day-12-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">README.md</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html#L12">K17 · Define the contract at each boundary</a> · <a href="#week-02-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-12-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Design a record manifest and a separate batch identifier derived from source and interval. Write how the same batch could be delivered twice. Defer database implementation.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass with all checker cases, evidence for both storage boundaries and two different failure classes. Keep partial K12 work marked partial. <a href="#week-02-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/03-filesystems.html">L03 · filesystems</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17 · linux systems deep dive</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html">C11 · io errors</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/18-project.html">C18 · project</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12 · persistent storage</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29 · Record validation</a>

<a id="week-02-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Run the fixture tests and independently capture duplicate diagnostics. Draw a table showing the file name, inode, Pod UID and claim UID before and after the week 2 storage lab. Add a stale but otherwise valid file as a negative control.</p>

```bash
make -C homelabs/foundations test
homelabs/foundations/bin/check homelabs/foundations/data/duplicate.txt
echo "$?"
```

### Evidence and interpretation

<p>Expect the checker to return 1 with both offending IDs. The stale file can still pass. Specify the independent timestamp and interval comparison needed to close that gap. Retain evidence of the previous valid result after failed publication.</p>

#### Replay the chapter ledger

<p>Predict window 3 twice. Run this from the repository root. The first fixture has an early fourth result. The second uses the exact time in the worked example.</p>

```bash
python3 homelabs/operations/lab.py ledger
(
  cd homelabs/operations || exit 1
  python3 - <<'PYTHON'
from lab import baseline, verdicts, GOOD
expected, rows = baseline()
rows[3] = [(expected[3], GOOD)]
result = verdicts(expected, rows)
print(result)
assert result[3] == 'late' and list(result.values()).count('good') == 3
PYTHON
)
```

<p>Compare 4/6 with 3/6. Restore the early timestamp, remove the observer for interval 4 and explain why the fixture alone cannot distinguish unknown coverage from a missing result.</p>

#### Commands and expected results · Records and storage

<p>In a fresh terminal start at the repository root. The following commands use the kit directory. Complete the profile checks in the course setup first.</p>

```bash
cd homelabs/foundations
```

<p>The checker accepts exactly 101, 102 and 103, once each, in any order. One optional trailing LF is allowed. Reject blank records, extra bytes, signs, spaces, embedded NUL and CR. Exit 0 means complete, 1 means rejected content, 2 means input or output failure. Require both duplicate 102 and missing 103 on stderr for the repeated fixture.</p>

```bash
# Reference baseline and your own implementation
make test
# When your executable supports stdin and an optional file argument:
# python3 tests/verify.py ./my-check
kubectl --context=core create namespace m1-w2
kubectl --context=core -n m1-w2 apply -f k8s/02-check.yaml
kubectl --context=core -n m1-w2 get pods
kubectl --context=core -n m1-w2 logs job/check-duplicate
kubectl --context=core -n m1-w2 logs job/check-unreadable
# Switch after gathering the evidence above.
minikube stop -p core
minikube start -p fleet --driver=docker --nodes=2 --container-runtime=containerd --cni=calico
minikube -p fleet addons enable csi-hostpath-driver
kubectl --context=fleet get nodes
kubectl --context=fleet get storageclass
# Proceed when the expected class exists and the driver is ready.
kubectl --context=fleet create namespace m1-store
kubectl --context=fleet -n m1-store apply -f ../../../k8s-learn/modules/networking-storage/persistent-storage/volumes.yaml
kubectl --context=fleet -n m1-store wait --for=condition=Ready pod/marker --timeout=180s
kubectl --context=fleet -n m1-store exec marker -- sh -c 'echo batch-17 | tee /durable/id /scratch/id'
kubectl --context=fleet -n m1-store get pod,pvc -o wide
```

<p>Continue with <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html#L178">K12 A</a> after writing the markers. Save UIDs with <code>get pod marker -o jsonpath="{.metadata.uid}"</code> and the corresponding PVC query. After Pod replacement expect /durable/id to survive and /scratch/id to disappear. If the CSI class differs, change only your working copy. A single-node default provisioner is insufficient evidence for the fleet exercise.</p>

<p><b>Same-Pod comparison.</b> Use this command in a fresh BusyBox Pod with a writable emptyDir mounted at /scratch and restartPolicy OnFailure. The first attempt should exit 7 and the second remain alive. Capture the previous termination record.</p>

```bash
if test -f /scratch/once; then
    echo same-volume
    exec sleep 600
fi
echo first > /scratch/once
exit 7
```

<a id="week-02-pass"></a>

### Assessment

Annotate each of the six rows, write the indicator formula and produce one fixture that would fool an attempt-based counter. Explain how the result changes during an observer outage.

The ledger tells you which windows failed. Next, decide how much risk to accept and how to allocate each deadline.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-03)

<a id="week-03"></a>

## 03 · Service objectives, error budgets and deadlines

**How much failure can the service absorb, and which work still fits before a deadline?**

**This week’s result** · A signed-off practice objective, a budget calculation and a shutdown timeline.

<a id="week-03-theory"></a>

### Choose a target that changes a decision

<p><strong>Decision:</strong> Preserve the last known good report with an explicit stale marker; stop admitting work that cannot finish. At 09:08:40 there are 80 seconds left. Reserve 20 for read verification: a 35-second dependency timeout and 5-second backoff leave only 20 seconds for a retry. Do not reset the 60-second dependency budget for the second attempt. If verifying actually takes 30 seconds, even that retry budget is too generous. Prefer bounded degradation over retry amplification.</p>

<p>Suppose the buyer accepts at most two missed reports in a normal week and fewer during stocktake. One source has 1,008 ten-minute windows per week. A 99.5% weekly target permits five whole misses, so that proposal fails the buyer’s test. A 99.8% weekly target permits two. A separate stocktake rule may still be needed. Negotiate with the consumer before promising a larger number of nines. For the remaining labs use 99.5% over 30 days as a deliberately different, fixed practice contract.</p>

<p>The permitted bad fraction is one minus the target. The fractional error budget equals the number of eligible opportunities times that fraction. For discrete outcomes retain the fractional value in calculations and round down only when asking how many complete failures fit. Compare the raw counts before rounding percentages for display.</p>

#### Calculate the threshold

<table><thead><tr><th>Closed windows</th><th>Bad windows</th><th>Good fraction</th><th>New failures that still fit</th></tr></thead><tbody>
<tr><td>4,320</td><td>0</td><td>100%</td><td>21</td></tr>
<tr><td>4,320</td><td>18</td><td>99.5833%</td><td>3</td></tr>
<tr><td>4,320</td><td>21</td><td>99.5139%</td><td>0</td></tr>
<tr><td>4,320</td><td>22</td><td>99.4907%</td><td>Already outside the objective</td></tr>
</tbody></table>

<p>The last two rows both display 99.5% at one decimal place. That dashboard cannot support a release decision. At 18 misses, 18 divided by 21.6 means 83.33% of the fractional budget is spent. Converting 21.6 windows into 216 minutes of downtime assumes each bad event is a continuous ten-minute outage. A complete but one-second-late report disproves that assumption.</p>

#### Choose the evaluation window

<p>A fixed calendar period makes review dates clear but creates a reset boundary. A rolling period follows recent experience. If a new bad interval enters a rolling window as an older bad interval leaves, the miss count can stay unchanged. Track both the rolling score and the current sequence of failures. A recovering score can hide a fresh incident.</p>

<p>A budget policy turns measurement into an agreement about action. In this lab, after 18 misses require evidence of a successful canary and a tested rollback before a risky rollout. After 22 misses pause discretionary changes, name an incident owner and allow only reviewed changes that reduce risk. Require verified recovery and a budget review before reopening. These thresholds are examples for the exercise. Justify changes using observed frequency, recovery time and consumer impact.</p>

#### Separate two clocks

<p>A monthly budget guides how much change to accept. A per-request deadline guides whether the next operation is worth starting. A worker with a healthy monthly score still has to stop work that cannot help this interval. Conversely, a depleted budget may be the strongest reason to ship a narrowly tested repair.</p>

### Apply the same reasoning to the worker

<p>A reporting request times out at the edge after 800 ms. The worker finishes successfully after 914 ms. Its timing record assigns 903 ms to opening input. Increasing CPU is a weak first response. Only 11 ms remain outside the observed wait. Start with the input path, then check whether the measurements describe the same request and use comparable clocks.</p>

#### Allocate a deadline

<p>A deadline is the last instant at which a result is useful. A timeout bounds one wait. With 800 ms total, 100 ms already spent and 50 ms reserved for returning an error, the next dependency has at most 650 ms. Starting two new 500 ms attempts sequentially cannot fit. Pass remaining time downward and cancel work that no longer has a useful consumer, except where consistency requires completing or rolling back a transaction.</p>

#### Shutdown is a protocol

<p>On a termination request stop taking work, resolve the active unit, publish only a verified result and exit within the remaining grace. A five-second unit plus two seconds of flush work and a three-second pre-stop step already consumes ten seconds. A 15-second allowance leaves five seconds of margin. Measure the slow path and account for work still routed during termination. A single process can stop cleanly while another replica starts the same batch, so retain the idempotency key.</p>

#### Interpret evidence

<p>Exit 137 is compatible with a kill signal. It does not identify the initiator. Correlate the termination reason, cgroup events, workload budget and the timeline. CPU throttling may increase latency with unchanged checksums and no restart. Treat an unavailable counter as missing evidence.</p>

#### Check your reasoning

<p>You have 21 bad windows. An engineer proposes a release that might miss one interval. Is the fractional remainder enough?</p>

<details class="solution"><summary>Compare your answer</summary><p>No. The remaining 0.6 of a window cannot absorb another whole miss. Modify the rollout to protect the delivery, wait for more room or use the documented exception path if the release itself reduces active harm.</p></details>

[Further reading](https://sre.google/workbook/error-budget-policy/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Make a release decision**

Apply the practice objective to the ledger rules you wrote in week 2. A release is expected to block publication for one complete interval. Decide whether you would allow it at 18, 21 and 22 prior misses. State whether the rollout can be rescheduled. Keep the 800 ms request timeout separate from the batch deadline.

<a id="day-13"></a>

**Mon · Day 13 · How should a worker stop?**

<a id="day-13-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="#week-03-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L493">DK12 · PID 1 and signals</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/09-boot-services-and-logs.html#L284">L09 · Understand a real .service file</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/09-boot-services-and-logs.html#L572">L09 · journalctl : ask narrow, reproducible que…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html#L430">L05 · Signals and shutdown behavior</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<ul><li><strong>DK12</strong> · Trace TERM, child reaping and the grace deadline. Compare exec, shell and init behavior using the C worker.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-12">Day 12 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Inspect an existing harmless unit read-only. Use systemctl show for main PID and result. Pair it with journalctl -u. For signal practice target only your own test worker.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw a timeline from deletion request to process exit. Mark where a partial report could become visible. <a href="#day-13-block-2">Next action →</a></p>

<a id="day-13-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/14-undefined-behavior.html#L8">C14 · What the language guarantees</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/19-threads-atomics.html#L8">C19 · Shared memory, separate execution</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/24-control-concurrency.html#L34">C24 · A signal handler notifies the main code</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-13-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Read the single-threaded signal example. Identify SIGINT and raise. Predict what happens if SIGTERM arrives mid-write. Draft a sigaction handler that only sets a volatile sig_atomic_t flag.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw a timeline from deletion request to process exit. Mark where a partial report could become visible. <a href="#day-13-block-3">Next action →</a></p>

<a id="day-13-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html#L115">K03 · Predict a sidecar&#x27;s lifecycle before choo…</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L12">K04 · Version populations, not mutable servers</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-13-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Return to core. Trace termination grace, preStop and process exit. Run K04’s baseline using web.yaml. Identify the init command, readiness target, ReplicaSet owner and named port.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Draw a timeline from deletion request to process exit. Mark where a partial report could become visible. <a href="#day-14">Next action →</a></p>

<a id="day-14"></a>

**Tue · Day 14 · When does allocated memory become resident?**

<a id="day-14-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L512">DK13 · Resource controls</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/A4-memory-addressing-and-virtual-memory.html#L95">LA4 · Experiment 2 — Reserve, touch, measure</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L27">L17 · Memory: distinguish reservation, residenc…</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<ul><li><strong>DK13</strong> · Limit CPU, memory and PIDs in one disposable service. Separate throttling, memory termination and explicit stop using measured evidence.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-13">Day 13 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Measure VSZ and RSS before and after touching pages. Compare /proc/PID/status with smaps_rollup where accessible. Explain why malloc success and resident memory differ.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a before-and-after memory table plus one timeline that shows when a replacement becomes eligible for traffic. <a href="#day-14-block-2">Next action →</a></p>

<a id="day-14-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/08-allocation.html#L12">C08 · Owner and Borrowed Pointer</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html#L13">C15 · Sanitizers</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-14-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a bounded 32 MiB allocation, check failure, touch the pages and free the buffer. Run make check-sanitize in c-learn. Keep environmental sanitizer failures separate from defects in the code.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a before-and-after memory table plus one timeline that shows when a replacement becomes eligible for traffic. <a href="#day-14-block-3">Next action →</a></p>

<a id="day-14-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L229">K04 · A. Measure a rolling change</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/web.yaml">web.yaml</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-14-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use K04’s client from K02 and measure v1 to v2 under requests. Track new versus old Pods and readiness. Run the kit worker separately. Start log capture before triggering a restart.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a before-and-after memory table plus one timeline that shows when a replacement becomes eligible for traffic. <a href="#day-15">Next action →</a></p>

<a id="day-15"></a>

**Wed · Day 15 · How do you isolate resource pressure?**

<a id="day-15-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L83">L17 · Isolation: compare what a workload sees w…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html#L54">L20 · Lab — separate guest quota, host contenti…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L39">L17 · CPU: distinguish runnable work, waiting, …</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-14">Day 14 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Read your cgroup membership. Locate the correct cgroup v2 directory before reading cpu.stat, memory.current and memory.events. Compare deltas. Distinguish guest contention from a group limit.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why a stalled rollout can coexist with successful client requests, and why neither tells you that the correct batch was published. <a href="#day-15-block-2">Next action →</a></p>

<a id="day-15-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/15-linux-processes-and-threads-in-c.html#L8">L15 · Handle signals and choose a clock</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/24-control-concurrency.html#L34">C24 · A signal handler notifies the main code</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/30-signal-worker.html">C30 · Signal worker</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-15-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare the repository signal example with src/worker.c in the kit. Send TERM after the first start. Verify one complete publication and no second start. Compare a controlled interruption in a separate run. Use C30 as a second worker implementation. Compare when it observes the stop flag.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why a stalled rollout can coexist with successful client requests, and why neither tells you that the correct batch was published. <a href="#day-15-block-3">Next action →</a></p>

<a id="day-15-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L231">K04 · B. Stop and undo a stalled revision</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L22">K04 · Three questions for the kubelet</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-15-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Cause a stalled revision with /missing. Observe healthy old endpoints, failed new readiness and rollout timeout. Undo and correct your local copy. Check logs from the gracefully terminated kit worker.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Explain why a stalled rollout can coexist with successful client requests, and why neither tells you that the correct batch was published. <a href="#day-16">Next action →</a></p>

<a id="day-16"></a>

**Thu · Day 16 · Which component enforces a limit?**

<a id="day-16-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/18-profiling-and-tracing.html#L21">L18 · Lab — reproduce slow work with little CPU</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/report.py">report.py</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/requests.tsv">requests.tsv</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-15">Day 15 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the report self-test and profile both modes. Reconcile r18’s worker success with edge status 504. Contrast r20. Distinguish the synthetic log evidence from your measured run.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Build a decision table with the first object or state you can observe, the enforcing component and the disconfirming evidence. <a href="#day-16-block-2">Next action →</a></p>

<a id="day-16-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html#L59">C15 · Inspect a stack frame in a debugger</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/14-undefined-behavior.html#L48">C14 · Conditions for valid access</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-16-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Trace an invalid index on paper. Write a regression case first, inspect a bounds check with GDB and rerun a corrected local copy under sanitizers. Keep the course’s intentionally unsafe sources unchanged.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Build a decision table with the first object or state you can observe, the enforcing component and the disconfirming evidence. <a href="#day-16-block-3">Next action →</a></p>

<a id="day-16-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/placement-and-eviction/index.html#L12">K06 · Feasibility first, preference second</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L17">K07 · Three authorities can say “no”</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L174">K07 · A. Observe three enforcement layers</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-16-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Stop core and return to fleet. Rebuild the kit on every node. For K07 A, separate quota rejection, unschedulable request and a running container that crosses a memory limit. Use different test objects and preserve node headroom.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Build a decision table with the first object or state you can observe, the enforcing component and the disconfirming evidence. <a href="#day-17">Next action →</a></p>

<a id="day-17"></a>

**Fri · Day 17 · Change only one limit**

<a id="day-17-block-1"></a>

**Block 1 · Lab 1 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L12">K07 · From physical hardware to placements</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L27">L17 · Memory: distinguish reservation, residenc…</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-16">Day 16 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run 03-normal then 03-tight in an otherwise empty namespace. Keep the allocation constant. Record the actual reason, exit status, stderr and events. Inspect the terminated Pod before any retry.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show how CPU limits can change duration without changing correctness. Do not use exit 137 as the sole explanation for a termination. <a href="#day-17-block-2">Next action →</a></p>

<a id="day-17-block-2"></a>

**Block 2 · Lab 2 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html#L13">L20 · Distinguish CPU work, memory locality, an…</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L17">K07 · Three authorities can say “no”</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-17-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the two CPU Jobs separately. Keep iterations constant. Compare elapsed time, checksum and throttling deltas. Repeat if sampling or node noise dominates. Note that a short job can finish before top samples it.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show how CPU limits can change duration without changing correctness. Do not use exit 137 as the sole explanation for a termination. <a href="#day-17-block-3">Next action →</a></p>

<a id="day-17-block-3"></a>

**Block 3 · Lab 3 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L105">L17 · Define the symptom before choosing a tool</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html#L46">K16 · Investigation one: timeout with healthy P…</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-17-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Shuffle the termination records from normal shutdown, memory pressure and CPU tests. Hide names during classification. State one plausible alternative and evidence that rules it out.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Show how CPU limits can change duration without changing correctness. Do not use exit 137 as the sole explanation for a termination. <a href="#day-18">Next action →</a></p>

<a id="day-18"></a>

**Sat · Day 18 · Investigate a missed deadline**

<a id="day-18-block-1"></a>

**Block 1 · Finish the lab · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L104">L17 · Capstone: investigate a slow, empty report</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/requests.tsv">requests.tsv</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/diagnose.py">Linux · Service diagnosis</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-17">Day 17 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write the first five observations you would collect from a delayed report. Analyze r17–r20. Explain how the edge can give up before downstream work finishes. In linux/labs/report-service run python3 diagnose.py worker ok and repeat with missing. Compare the evidence.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass if you distinguish the layer for each failure, support the conclusion with independent evidence and show correct output after repair. <a href="#day-18-block-2">Next action →</a></p>

<a id="day-18-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html#L12">K16 · Turn symptoms into hypotheses</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L180">K07 · Assessment criteria</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-18-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Timed test, 40 minutes. Identify the cause of a resource failure and a readiness failure. Restore the baseline and prove the checker still returns the correct verdict.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass if you distinguish the layer for each failure, support the conclusion with independent evidence and show correct output after repair. <a href="#day-18-block-3">Next action →</a></p>

<a id="day-18-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html#L71">C15 · Make a regression test before fixing the …</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L128">L17 · Lab — preserve the last good report</a> · <a href="#week-03-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-18-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Record a regression test, a resource comparison and the shutdown contract. Repeat the week 1 redirect exercise from memory. Review one incident using a UTC timeline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass if you distinguish the layer for each failure, support the conclusion with independent evidence and show correct output after repair. <a href="#week-03-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/09-boot-services-and-logs.html">L09 · boot services and logs</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/15-linux-processes-and-threads-in-c.html">L15 · linux processes and threads in c</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20 · resource and cloud performance</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/24-control-concurrency.html">C24 · control concurrency</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html">K04 · deployments</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07 · capacity and autoscaling</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/30-signal-worker.html">C30 · Signal worker</a>

<a id="week-03-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Run a bounded CPU sample and the worker integration test. Use a private directory for manual worker runs because the worker replaces result.txt. Apply the separate limited Jobs from week 3 only in your disposable profile.</p>

```bash
make -C homelabs/foundations test
homelabs/foundations/bin/pressure cpu
```

### Evidence and interpretation

<p>Show one completed unit after mid-unit TERM and no subsequent unit. In the cluster comparison demand a time series or counter delta for a CPU claim. A missing observation is a legitimate blocked result.</p>

#### Test the budget boundary

```bash
python3 homelabs/operations/lab.py capacity --bad 21
python3 homelabs/operations/lab.py capacity --bad 22
```

<p>Compare the within_slo flags. The program reports remaining whole windows. Calculate the fractional balance alongside it. Leave the queue model for week 11.</p>

#### Commands and expected results · Limits and shutdown

<p>In a fresh terminal start at the repository root. The following commands use the kit directory. Complete the profile checks in the course setup first.</p>

```bash
cd homelabs/foundations
```

<p>Use the independent worker model to isolate shutdown behavior. It writes a simulated result to its own working directory and renames it after a bounded unit. It does not call the checker or persist reports across Pod replacement. Test in a fresh directory.</p>

```bash
make bin/worker
worker="$PWD/bin/worker"
(
    dir=$(mktemp -d) || exit 1
    cd "$dir" || exit 1
    "$worker" 2>events &
    pid=$!
    sleep 1
    kill -TERM "$pid"
    wait "$pid"
    cat events result.txt
)
minikube stop -p fleet
minikube start -p core
kubectl --context=core create namespace m1-worker
kubectl --context=core -n m1-worker apply -f k8s/03-worker.yaml
kubectl --context=core -n m1-worker rollout status deployment/worker --timeout=180s
# Terminal A. Start before the restart. Wait for a start message.
kubectl --context=core -n m1-worker logs -f deployment/worker
# Terminal B. Observe the old stream until it closes.
kubectl --context=core -n m1-worker rollout restart deployment/worker
kubectl --context=core -n m1-worker rollout status deployment/worker --timeout=180s
```

<p>The signal handler only sets a flag. The active unit should finish, then the process exits. Compare the publication time with the 15-second grace period. A rolling replacement can overlap with the old process. Single-writer behavior per container alone cannot prevent duplicate work in a shared database.</p>

```bash
minikube stop -p core
minikube start -p fleet
minikube -p fleet image build --all -t month-one:v1 .
kubectl --context=fleet create namespace m1-limits
# Repeat individually with tight, cpu-fast and cpu-slow after each prior run ends.
case_name=normal
kubectl --context=fleet -n m1-limits apply -f "k8s/03-$case_name.yaml"
kubectl --context=fleet -n m1-limits get pods -l "job-name=$case_name"
kubectl --context=fleet -n m1-limits describe pods -l "job-name=$case_name"
kubectl --context=fleet -n m1-limits logs "job/$case_name"
```

<p>The memory run touches 32 MiB under 96 MiB or 16 MiB limits. A low-limit run may be killed, fail allocation or exhibit different behavior under the available controller. Inspect actual state. For CPU compare 1 core and 100m on the same checksum calculation. Use deltas in cpu.stat when visible. Never substitute machine-wide statistics for an unavailable container counter.</p>

<a id="week-03-pass"></a>

### Assessment

Compute both the fractional and whole-window budgets without a calculator script. Draft an explicit change policy. Demonstrate that the shutdown path stays within its own grace allowance.

Once the objective is explicit, instrumentation must tell you which mechanism is about to violate it.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-04)

<a id="week-04"></a>

## 04 · Observability and fault isolation

**How do you decide which signal deserves attention when different dashboards disagree?**

**This week’s result** · A fault matrix with a control observation that can disprove each suspected cause.

<a id="week-04-theory"></a>

### Start where the consumer stands

<p><strong>Decision:</strong> Hold the release even though it is Ready. At 09:00 the resolver points to the intended Service, TCP connects and the 09:03 response is 200 with exactly three IDs. Its published key is 08:50. Compare the writer’s 09:00 file with the reader’s open descriptor and mount before blaming DNS; a cached proxy or a writer that never published fits the external symptoms too. Bypass the cache in a controlled comparison, verify the filesystem identity, then repeat from the real reader. A retry returning the same old bytes proves nothing new.</p>

<p>A black-box probe asks whether a user-visible operation succeeds. A white-box signal reports an internal state such as pool occupancy or a failed restart. Combine the two views. A backend can be healthy and unreachable, and a route can work while the returned data is invalid.</p>

#### Separate five questions

<ol class="obj-steps" data-object="steps" data-source="week-04-probe-order">
<li>Resolve the expected name from the actual client namespace. Compare its answer with the Service.</li>
<li>Check the selected endpoints and their readiness.</li>
<li>Attempt TCP using the intended port.</li>
<li>Issue the HTTP request with the correct hostname and protocol.</li>
<li>Finally validate the returned batch against the independent manifest.</li>
</ol>

<p>Record the first failed step. Mark later checks as unevaluated when their prerequisites failed.</p>

<p>A working Pod IP plus a failing Service suggests a difference between those paths. It does not uniquely identify kube-proxy. Compare selector, port mapping and ready EndpointSlices first. A direct application port forward skips the ingress controller, so it cannot prove a routing rule matched.</p>

#### Monitor the golden signals

<p>For each request class measure rate, errors, latency and saturation. Distinguish success latency from failure latency because a quick rejection can improve an overall average. On a data service add deadline misses and freshness. Keep dynamic identifiers in structured logs or traces. A time series per batch grows without a useful bound.</p>

### Choose evidence for a question

<p>A report consumer sees an old interval. Start with a hypothesis that would change the next action. “DNS failed” predicts that the intended name cannot be resolved from the consumer’s network. “Readiness removed the backend” predicts that the Service still resolves but has no eligible destination. “The file is stale” predicts that an HTTP request may succeed and still identify an earlier interval. Write the prediction before running the command. This limits the temptation to treat any noisy graph as the cause.</p>

#### Use three instruments together

<table><thead><tr><th>Evidence</th><th>Question it answers</th><th>Blind spot</th></tr></thead><tbody>
<tr><td>Metrics</td><td>When did the failure rate change, and which source class is affected?</td><td>Aggregation discards individual paths</td></tr>
<tr><td>Structured logs</td><td>Which input, attempt, deployment and result were recorded?</td><td>Crashed or silent producers may emit nothing</td></tr>
<tr><td>Traces</td><td>Where did time accumulate in one execution?</td><td>Sampling may omit the rarest failure</td></tr>
<tr><td>Independent probe</td><td>What did this reader actually receive?</td><td>One vantage point cannot represent all clients</td></tr>
</tbody></table>

<p>Use a stable batch key across retries and a distinct attempt ID inside each execution. A request trace can end at queue submission and resume as a linked worker operation. If you only time the worker span, a ten-minute queue wait disappears. Record queue entry and claim time explicitly. Watch for skew before subtracting timestamps recorded on different machines.</p>

#### Read a latency distribution

<p>Suppose 98 requests take 100 ms and two take 5 seconds. The mean is 198 ms. The nearest-rank p99 is 5 seconds. A user hitting a slow request experiences neither the mean nor the median. A ten-sample series cannot provide a stable estimate of a rare tail. Report the sample count and the time range. To combine instances, merge compatible histogram bucket counts and calculate a new quantile. Averaging their individual p99 values loses the underlying populations.</p>

<p>For a concrete objective such as “finish within 800 ms,” a histogram bucket at that threshold can count compliant operations directly. Include failed requests in the denominator if the consumer treats them as bad. Plot a separate latency distribution by outcome so fast failures are visible.</p>

#### Control the cost of visibility

<p>A metric with 20 services, 10 routes and 5 status classes can produce 1,000 combinations even before replicas and histogram buckets. Adding a new batch ID every ten minutes prevents reuse of those series. Keep the batch ID in logs and traces. Keep the label set small enough that an owner can act on every dimension. Test the observer itself by deliberately removing one signal.</p>

#### Check your reasoning

<p>Service DNS resolves, the endpoint is Ready and the Pod responds on 80. The Service points at 8081. Would removing readiness help?</p>

<details class="solution"><summary>Compare your answer</summary><p>The route selects a valid backend but invokes the wrong port. Test port 8081 on the selected Pod to challenge that diagnosis. Restore the mapping and repeat the original client request. Readiness correctly reports a different port and should remain in place.</p></details>

[Further reading](https://sre.google/sre-book/monitoring-distributed-systems/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Prove one hypothesis wrong**

Choose a deadline miss from week 3. Write the first observation that would implicate DNS and one that would rule it out. Repeat for routing, application health and content. Run the five variations in the command sheet. Keep one failed prediction and explain how the evidence changed your next command.

<a id="day-19"></a>

**Mon · Day 19 · How does a name become an address?**

<a id="day-19-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="#week-04-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L552">DK14 · Networking</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L816">L10 · Lab 3 — Decode real routes</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L825">L10 · Lab 5 — Verify subnet calculations</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L860">L10 · Lab 11 — Compare resolver layers</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<ul><li><strong>DK14</strong> · Trace a request through a bridge, virtual interfaces, service DNS and the receiving socket. Compare container loopback with the service name.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-18">Day 18 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Draw the Mac, VM, Minikube node, Pod and Service boundaries. Record ip route get for a known lab address and compare getent with a DNS query. Calculate the network and broadcast for a test IPv4 prefix.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Record what each address represents. Show the short name, the namespace-qualified name and the observed cluster domain. <a href="#day-19-block-2">Next action →</a></p>

<a id="day-19-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/13-linker-abi.html#L8">C13 · What the Linker Does</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/21-stream-formats.html#L9">C21 · Formatted input and stream orientation</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html#L7">C28 · Streams, descriptors and system calls</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/31-address-resolution-tcp.html">C31 · DNS and TCP</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-19-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare read with a C stream. Write a resolver using getaddrinfo and freeaddrinfo. Keep errors from the name service separate from errno. Use the kit TCP client as a reference. Follow C31 for the resolver. Keep a separate verdict for the connect step.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Record what each address represents. Show the short name, the namespace-qualified name and the observed cluster domain. <a href="#day-19-block-3">Next action →</a></p>

<a id="day-19-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L98">K09 · Name resolution is another connection</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L176">K09 · A. Trace a successful request</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/web.yaml">web.yaml</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-19-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> On fleet place one K04 backend and one client on different nodes as in K09 A. Confirm placement. Resolve web within the same namespace and from a second namespace. Explain the short-name difference.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Record what each address represents. Show the short name, the namespace-qualified name and the observed cluster domain. <a href="#day-20">Next action →</a></p>

<a id="day-20"></a>

**Tue · Day 20 · What does TCP success prove?**

<a id="day-20-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L581">DK15 · Ports and reachability</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L853">L10 · Lab 9 — Start a controlled local HTTP ser…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L858">L10 · Lab 10 — Observe an intentional connectio…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<ul><li><strong>DK15</strong> · Distinguish bind address, EXPOSE, internal ports and host publication. Reproduce successful DNS with a refused connection.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-19">Day 19 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use the controlled local service in L10. Record a successful response, a 404 and a refusal after stopping the listener. Correlate curl, ss and server logs.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove one failure after name resolution and one after TCP connection. Explain why the local socketpair never exercised DNS or routing. <a href="#day-20-block-2">Next action →</a></p>

<a id="day-20-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html#L17">L16 · Lab — observe readiness and EOF without a…</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html#L15">C28 · Lab: Copy bytes without assuming full tra…</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/src/28_copy.c">28_copy.c</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-20-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the Unix socketpair lab, then the byte copier and exact-byte comparison. Extend your resolver to iterate addresses, create sockets, connect and close each descriptor. Use an outer timeout.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove one failure after name resolution and one after TCP connection. Explain why the local socketpair never exercised DNS or routing. <a href="#day-20-block-3">Next action →</a></p>

<a id="day-20-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L61">K09 · The virtual frontend and its backend list</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L127">K09 · Worked investigation: answer from DNS, no…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-20-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare the Pod IP, ClusterIP and Service name from the client. Follow selector, ready EndpointSlice, port and named targetPort. Predict what breaks if the target port has no listener.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Prove one failure after name resolution and one after TCP connection. Explain why the local socketpair never exercised DNS or routing. <a href="#day-21">Next action →</a></p>

<a id="day-21"></a>

**Wed · Day 21 · Can healthy HTTP hide damaged data?**

<a id="day-21-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L616">DK16 · Compose</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L872">L10 · Lab 12 — Separate name lookup, TCP, TLS, …</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L792">L10 · 10.5 A successful request can still be slow</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<ul><li><strong>DK16</strong> · Wire a reader and a verifier with isolated networking, configuration, volumes and a bounded one-shot job. Inspect the resolved configuration.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-20">Day 20 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Record lookup, connect and total time for one known lab request. Explain that curl’s phase timestamps accumulate. Separate a connection refusal from a slow response.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep an ordered evidence chain from resolver output to actual IDs. Identify the earliest failing layer in each experiment. <a href="#day-21-block-2">Next action →</a></p>

<a id="day-21-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html#L48">C28 · Keep a portable core and a target-specifi…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html#L13">L16 · Design a stream server around message bou…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-21-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Bound the probe with timeout 5 and add monotonic timing. Fetch to a temporary file only after checking HTTP success. Test the content independently. Use exit 3 for a failed fetch at the wrapper boundary.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep an ordered evidence chain from resolver output to actual IDs. Identify the earliest failing layer in each experiment. <a href="#day-21-block-3">Next action →</a></p>

<a id="day-21-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L642">DK17 · Health and recovery</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L22">K04 · Three questions for the kubelet</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L178">K09 · B. Build a fault matrix</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<ul><li><strong>DK17</strong> · Compare startup order, health conditions and restart policies. Demonstrate valid HTTP with invalid records and prove independent recovery.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-21-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Start 04-site in a fresh fleet namespace. Check /ready and /batch.txt independently. Run the delivery Job. Change only one selector or targetPort and restore before the next test.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep an ordered evidence chain from resolver output to actual IDs. Identify the earliest failing layer in each experiment. <a href="#day-22">Next action →</a></p>

<a id="day-22"></a>

**Thu · Day 22 · Which route did you actually test?**

<a id="day-22-block-1"></a>

**Block 1 · Linux · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L878">L10 · Lab 13 — Investigate routes versus HTTP f…</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html#L885">L10 · Lab 14 — Recognize service-binding scope …</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-21">Day 21 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Draw the path through the controller and the path through a direct app port-forward. Explain Host, SNI, SAN and issuing CA. Inspect the route before testing it.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Demonstrate that a direct backend request can pass while routing fails. Record the controller result or mark the edge path blocked. Do not award the full Gateway or TLS assessment for an HTTP test. <a href="#day-22-block-2">Next action →</a></p>

<a id="day-22-block-2"></a>

**Block 2 · C · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html#L48">C28 · Keep a portable core and a target-specifi…</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html#L31">C11 · EOF follows a read attempt</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-22-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a wrapper that never validates leftover content after a failed fetch. Compare the valid response with a successful HTTP response containing a duplicate. Keep transport errors distinct from bad data.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Demonstrate that a direct backend request can pass while routing fails. Record the controller result or mark the edge path blocked. Do not award the full Gateway or TLS assessment for an HTTP test. <a href="#day-22-block-3">Next action →</a></p>

<a id="day-22-block-3"></a>

**Block 3 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html#L12">K11 · The path to the page</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html#L199">K11 · A. Route with trusted test TLS</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html#L137">K11 · Separate certificate choice, trust, and r…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-22-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use the course’s Traefik ingress path on fleet. Confirm controller and IngressClass. First test HTTP with the expected and wrong Host through the controller. If configured, verify TLS with the trusted lab CA. Record missing prerequisites explicitly.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Demonstrate that a direct backend request can pass while routing fails. Record the controller result or mark the edge path blocked. Do not award the full Gateway or TLS assessment for an HTTP test. <a href="#day-23">Next action →</a></p>

<a id="day-23"></a>

**Fri · Day 23 · Build a five-fault matrix**

<a id="day-23-block-1"></a>

**Block 1 · Lab 1 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L178">K09 · B. Build a fault matrix</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html#L12">K16 · Turn symptoms into hypotheses</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-22">Day 22 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run baseline, nonexistent name and bad Service selector as separate cases. Before each change predict resolver result, ready endpoints, TCP and HTTP. Restore and retest baseline between cases.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save the complete fault matrix with one baseline and five isolated faults. Identify exactly which monitoring signal misses each problem. <a href="#day-23-block-2">Next action →</a></p>

<a id="day-23-block-2"></a>

**Block 2 · Lab 2 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L127">K09 · Worked investigation: answer from DNS, no…</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L53">K04 · Worked release: all containers start, rol…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-23-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Point targetPort at an unused numeric port. Restore it. Then remove the readiness file in the projected ConfigMap while keeping the same Pod. Wait for projection and failure thresholds before concluding.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save the complete fault matrix with one baseline and five isolated faults. Identify exactly which monitoring signal misses each problem. <a href="#day-23-block-3">Next action →</a></p>

<a id="day-23-block-3"></a>

**Block 3 · Lab 3 · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">README.md</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html#L97">K17 · Worked ledger: detect missing work withou…</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-23-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Keep readiness healthy and return 101, 102, 102. Run a new uniquely named delivery Job. Show the HTTP response and checker result. Restore good data and repeat. Distinguish a corrected file from a replayed batch.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save the complete fault matrix with one baseline and five isolated faults. Identify exactly which monitoring signal misses each problem. <a href="#day-24">Next action →</a></p>

<a id="day-24"></a>

**Sat · Day 24 · Run the month-end practical**

<a id="day-24-block-1"></a>

**Block 1 · Finish the lab · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html#L119">K16 · Assessment criteria</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html#L104">L17 · Capstone: investigate a slow, empty report</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-23">Day 23 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Rebuild a clean baseline in a new namespace. Use only saved instructions. Run one good and one intentionally bad check. Select two fault scenarios without looking at your answer table.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when your report can distinguish healthy infrastructure, correct data and delivery on time. Preserve incomplete repository assignments in the backlog. <a href="#day-24-block-2">Next action →</a></p>

<a id="day-24-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html#L182">K09 · Assessment criteria</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html#L235">K04 · Assessment criteria</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-24-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Timed test, 90 minutes plus 30 minutes for evidence. Diagnose two incidents, restore the service and prove correct contents twice. Include one process or resource fault and one routing or data fault.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when your report can distinguish healthy infrastructure, correct data and delivery on time. Preserve incomplete repository assignments in the backlog. <a href="#day-24-block-3">Next action →</a></p>

<a id="day-24-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html#L12">K17 · Define the contract at each boundary</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">README.md</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kubernetes · Pipeline reference</a> · <a href="#week-04-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-24-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Score the month. Write a one-page runbook with symptom, first observation, decision, repair, rollback and verification. Decide what to repeat before week 5. Define the next batch ID and delivery deadline. Read the runnable reference contract. Map a delivery key to a source and timestamp.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Pass when your report can distinguish healthy infrastructure, correct data and delivery on time. Preserve incomplete repository assignments in the backlog. <a href="#week-04-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html">L10 · networking</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html">L16 · linux ipc sockets and terminals</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html">C28 · systems boundaries</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html">K09 · service discovery</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html">K11 · ingress gateway tls</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/31-address-resolution-tcp.html">C31 · DNS and TCP</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/diagnose.py">Linux · Service diagnosis</a>

<a id="week-04-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Start the synthetic HTTP service in terminal A. Run the remaining lines in terminal B. Compare a connected socket, the HTTP status and the independent validation verdict. Stop the server with Ctrl+C.</p>

```bash
python3 homelabs/operations/lab.py serve
# Terminal B
make -C homelabs/foundations all
timeout 5 homelabs/foundations/bin/tcp 127.0.0.1 8765
curl -i http://127.0.0.1:8765/duplicate
curl -fsS http://127.0.0.1:8765/duplicate | homelabs/foundations/bin/check
```

### Evidence and interpretation

<p>The final pipeline is a demonstration of bad content on a successful fetch. For a real check, fetch to a fresh temporary path and test curl’s status before invoking the checker. Complete the five-fault matrix below and include one disconfirming observation per diagnosis.</p>

#### Commands and expected results · Network and delivery

<p>In a fresh terminal start at the repository root. The following commands use the kit directory. Complete the profile checks in the course setup first.</p>

```bash
cd homelabs/foundations
```

<p>Start with exact bytes in C28, then compare the local Unix pair with a real Service connection. Use the kit client inside the lab. Its resolver, connect and check results are separate observations.</p>

```bash
(
    cd ../../../c-learn || exit 1
    make build/28_copy || exit 1
    printf 'ABC\n' | ./build/28_copy | cmp - <(printf 'ABC\n')
    printf 'cmp status=%s\n' "$?"
)
kubectl --context=fleet create namespace m1-web
kubectl --context=fleet -n m1-web apply -f k8s/04-site.yaml
kubectl --context=fleet -n m1-web rollout status deployment/web --timeout=180s
kubectl --context=fleet -n m1-web wait --for=condition=Ready pod/client --timeout=180s
# Short shell function for this namespace only. Define it in each new terminal.
month_web() { kubectl --context=fleet -n m1-web "$@"; }
month_web get pods -o wide
month_web get endpointslices -l kubernetes.io/service-name=web -o yaml
month_web exec client -- nslookup web
month_web exec client -- timeout 5 /opt/lab/tcp web 80
month_web exec client -- wget -T 4 -SO- http://web/batch.txt
month_web apply -f k8s/04-fetch.yaml
month_web get jobs,pods
month_web logs job/delivery
```

<p>The client lasts six hours. At the start of a later session, recreate only your finished client Pod, then reapply the baseline and wait for readiness. Preserve the earlier Job. Give each new Job a unique name in a working copy. A completed Job will not rerun just because input changed.</p>

```bash
# Run one fault at a time. Observe before the corresponding repair.
# A. Nonexistent Service name
month_web exec client -- nslookup web-missing
# B. Selector mismatch, then restore
month_web patch svc web --type=merge -p '{"spec":{"selector":{"app":"no-backend"}}}'
# Collect observations here.
month_web patch svc web --type=merge -p '{"spec":{"selector":{"app":"web"}}}'
# C. Wrong numeric target port, then restore
month_web patch svc web --type=json -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":8081}]'
# Collect observations here.
month_web patch svc web --type=json -p '[{"op":"replace","path":"/spec/ports/0/targetPort","value":"http"}]'
# D. Remove the readiness file. Wait for projected volume refresh.
month_web patch configmap page --type=merge -p '{"data":{"ready":null}}'
# Check Pod readiness, restart count and endpoints before restoring.
month_web patch configmap page --type=merge -p '{"data":{"ready":"yes"}}'
# E. With readiness restored, change only the contents.
month_web patch configmap page --type=merge -p '{"data":{"batch.txt":"101\n102\n102\n"}}'
# Repeat until the expected changed bytes actually arrive, then run a NEW Job.
month_web exec client -- wget -T 4 -SO- http://web/batch.txt
sed 's/name: delivery$/name: delivery-bad/' k8s/04-fetch.yaml | month_web create -f -
# Wait for termination and capture logs before restoring the baseline.
month_web logs job/delivery-bad
month_web apply -f k8s/04-site.yaml
# Confirm projected data is good and the backend is Ready before the final Job.
sed 's/name: delivery$/name: delivery-restored/' k8s/04-fetch.yaml | month_web create -f -
```

<p>Use <code>kubectl get endpointslices</code> with readiness conditions. An address can remain listed while unusable. A failed request can surface as a timeout or a refusal. The table predicts layers, not an exact network error string. Verify your own dataplane.</p>

<table><tr><th>Condition</th><th>Name</th><th>Ready endpoints</th><th>Transport or HTTP</th><th>Content verdict</th></tr>
<tr><td>Baseline</td><td>Resolves</td><td>One</td><td>200</td><td>Complete</td></tr>
<tr><td>Missing name</td><td>Fails</td><td>Original Service unaffected</td><td>No connection to that name</td><td>Not evaluated</td></tr>
<tr><td>Bad selector</td><td>Resolves</td><td>None selected</td><td>Service request fails</td><td>Not evaluated</td></tr>
<tr><td>Bad port</td><td>Resolves</td><td>Ready, wrong port</td><td>No listener at target</td><td>Not evaluated</td></tr>
<tr><td>Not ready</td><td>Resolves</td><td>No ready backend</td><td>Direct Pod may still serve data</td><td>Service path unavailable</td></tr>
<tr><td>Duplicate</td><td>Resolves</td><td>One</td><td>200</td><td>Exit 1, missing 103</td></tr></table>

<p>For the edge exercise follow <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html#L199">K11 A</a> separately. Confirm controller ownership and a route to the Service. Test the expected host and a nonmatching host through the controller. A direct application port-forward bypasses that test. Keep private keys and raw credentials outside both the notes and repositories.</p>

<a id="week-04-pass"></a>

### Assessment

Build a matrix for name, selection, port, readiness and bad content. For each row identify one passing signal that could mislead you and the first observation that isolates the failure.

### Month-end assessment

<p>Score each item from 0 to 5. Use 0 for a missing demonstration, 1 for an unsupported claim, 2 for a simulation, 3 for a guided run, 4 for an independent run with evidence and 5 for an independent run plus a successful variation. This is a suggested self-assessment.</p>

<table><tr><th>Skill</th><th>Two demonstrations · 5 points each</th></tr>
<tr><td>Linux</td><td>Trace a failure from a descriptor or process. Explain a cgroup measurement using a controlled comparison.</td></tr>
<tr><td>C</td><td>Pass the checker tests with your own implementation. Explain a short transfer, ownership or signal-safety decision and test a variation.</td></tr>
<tr><td>Kubernetes</td><td>Recover a failed rollout or Job. Demonstrate the storage boundary with UIDs and markers.</td></tr>
<tr><td>Networking</td><td>Localize a Service fault with endpoint evidence. Show an HTTP 200 that fails the independent record check.</td></tr>
<tr><td>Incident response</td><td>Reproduce the fault in a clean namespace. Restore it and prove two correct results with a timeline.</td></tr></table>

<b>Suggested target · 40/50 with no area below 6/10.</b> Repeat any failed or simulated critical check before claiming it. Treat delivery correctness and verified recovery as mandatory. An exported checklist records time and notes, not a credential.

#### Carry into month 2

<p>Keep the first month’s runbook, fixture matrix and image recipe. The original repository exercises remain the source for formal marks. Return to <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/placement-and-eviction/index.html#L80">K06 node maintenance</a>, <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html#L176">K07 autoscaling</a>, K08 identity, K10 policies, the full Gateway and TLS tasks and K12 B StatefulSet recovery. For C, revisit the full C18 project, callbacks and concurrency prerequisites. For Linux, continue profiling, capacity and service operations as the Kubernetes workload grows.</p>

<p>The next milestone is the <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">ten-minute capstone</a>. Define one expected delivery per source and interval, keep retries under the same batch ID, and compare an independent expected ledger with durable outputs. Require exactly ten outputs after ten distinct inputs and three identical retries. Report an absent delivery even when every observed request succeeded.</p>

<footer>Finish by saving sanitized evidence. Stop the active lab profile when done. Inspect dedicated resources and PVC reclaim settings before any cleanup. Keep these study files separate from production configurations.</footer>

A healthy path under one request may fail under load. Measure how much demand fits after a component disappears.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-05)

<a id="week-05"></a>

## 05 · Capacity planning and failure domains

**What promise survives the loss of the busiest node during a rollout?**

**This week’s result** · A capacity worksheet for normal operation, deployment and a lost node.

<a id="week-05-theory"></a>

### Capacity is measured against useful work

<p><strong>Decision:</strong> Do not drain the worker until two replicas plus surge can still fit after the planned loss. Two 900m eligible nodes each fit one 600m request, not three in aggregate. With one 1200m and one 900m, three fit if constraints allow, but losing the larger node leaves one slot. If anti-affinity disallows colocation, 1200m does not buy a second eligible slot. Ask for admitted placements as well as allocatable CPU before deciding.</p>

<p>You need to serve 80 checks per second. A replica can complete 50 per second in a benchmark, but its p99 latency exceeds the agreed threshold above 35. Use 35 as the initial sustainable rate. Dividing 80 by 50 suggests two replicas. Dividing by the sustainable rate gives three. If any one replica may fail, provision at least four, then check whether the others can carry the traffic after that failure. The rate is an experimental result tied to a particular mix of inputs.</p>

<p>Now place four replicas across two nodes, two per node. Losing either node leaves 70 checks per second. The replica calculation looked safe because it assumed one failed replica. The actual failure unit removes two. A third node and appropriate spreading, or more usable capacity per surviving node, may change the outcome. Explicitly test each proposed placement.</p>

#### Write a failure envelope

<table><thead><tr><th>Condition</th><th>Serving replicas</th><th>Sustainable rate</th><th>Result at 80 per second</th></tr></thead><tbody>
<tr><td>Four healthy</td><td>4</td><td>140/s</td><td>60/s spare</td></tr>
<tr><td>One process unavailable</td><td>3</td><td>105/s</td><td>25/s spare</td></tr>
<tr><td>One of two equal nodes lost</td><td>2</td><td>70/s</td><td>10/s deficit</td></tr>
<tr><td>Two lost for three minutes</td><td>2</td><td>70/s</td><td>1,800 queued if nothing is shed</td></tr>
</tbody></table>

<p>A three-minute disruption can have a longer user-visible effect. After restoration, 60 spare completions per second clear the queue in 30 seconds under the simplified model. If the consumer deadline was already missed, that catch-up repairs freshness without erasing the incident. A queue is temporary storage for delay. Document how much delay the consumer can tolerate.</p>

#### Map demand to resources

<p>Throughput is constrained by the narrowest stage at the current workload mix. If every check performs two database queries and the database sustains 140 queries per second, the end-to-end ceiling is 70 checks per second even with four healthy replicas. Adding workers now increases competition. Test one resource at a time. Measure queue age, database wait, CPU throttling and useful output on the same interval.</p>

<p>Kubernetes requests affect placement. Limits constrain runtime. Actual headroom also depends on resource sharing, network bandwidth and downstream quotas. The scheduling model below intentionally covers only CPU requests. Separate a Pending Pod, which never started, from a running but throttled Pod. Their dashboards can show the same backlog while the repairs differ.</p>

#### Design an honest experiment

<p>Warm the application first. Fix payload size, error mix and concurrency, then sweep offered rate and repeat around the first threshold crossing. Record the highest rate that satisfies both latency and correctness, together with resource costs. A load generator that waits for each response reduces demand when the service slows. Record offered and completed work separately to reveal that bias.</p>

### Translate the model to a cluster

<p>Three replicas on one failure domain can disappear together. Determine what must continue after losing a process, a node or a shared dependency. Count independent placement options and remaining useful capacity. A replica count describes desired state. It cannot tell you whether a surge Pod will fit.</p>

#### Resource fragmentation

<p>Two nodes each have 900m free CPU. A Pod requests 600m. There is 1800m in aggregate, yet only two replicas fit because a single Pod must fit on one node. A rolling update requiring a third concurrent replica stalls. With 1200m and 900m free there are three slots. This simple model ignores memory, volume locality, affinity and existing quotas. Recover those dimensions when the scheduler disagrees with the model.</p>

#### Quantify dependency risk

<p>Two serial dependencies with independent availability 99.9% each give 0.999 × 0.999 = 99.8001% for a path requiring both. Two redundant paths would appear much stronger if either could handle all traffic independently. Shared DNS, an identity provider, a database or the physical VM invalidates that assumption. Write down common causes before assigning a reliability number.</p>

<p>A disruption budget constrains eligible voluntary evictions. It cannot supply spare resources or prevent an unexpected machine loss. Local Minikube nodes share a machine, so a node drill only tests a subset of real failure modes.</p>

#### Check your reasoning

<p>All four replicas are ready. Each can serve 35 checks per second. Can you promise 100 per second after one process failure?</p>

<details class="solution"><summary>Compare your answer</summary><p>The replica-only envelope suggests 105 per second. The database limit above caps useful work at 70. You cannot make the promise without reducing queries per check or increasing measured downstream capacity and confirming the entire path.</p></details>

[Further reading](https://sre.google/sre-book/addressing-cascading-failures/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Find the smallest safe deployment**

Use the signals from week 4. Draw four replicas spread 2 + 2 across nodes. Estimate the oldest queued age after a node loss at 80 arrivals per second. Try 2 + 2 + 1 on three nodes. Compare the surviving replicas after the largest loss, then impose the shared database ceiling. State which constraint you would change first.

<a id="day-25"></a>

**Mon · Day 25 · What capacity is allocatable?**

<a id="day-25-block-1"></a>

**Block 1 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="#week-05-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L675">DK18 · Troubleshooting</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L609">OBS15 · Kubernetes visibility</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>DK18</strong> · Correlate logs, inspect, events, stats, exit status and process state. Map the evidence to Pod, Service, probe and Job behavior.</li><li><strong>OBS15</strong> · Correlate restarts, requests, limits, throttling, EndpointSlices and rollout events.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-24">Day 24 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use a clean fleet-drain two-node Minikube profile for stateless scheduling drills. Inspect node allocatable resources.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-25-block-2">Next action →</a></p>

<a id="day-25-block-2"></a>

**Block 2 · Platform operations · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L61">TF01 · Desired state</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L95">TF02 · Execution model</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>TF01</strong> · Describe the differences between declared, recorded and actual infrastructure.</li><li><strong>TF02</strong> · Trace init, validate, plan and apply using disposable local resources.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-25-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Package the checker into a Helm chart. Separate defaults from environment values.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-25-block-3">Next action →</a></p>

<a id="day-25-block-3"></a>

**Block 3 · Access and networking · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L110">OBS01 · Telemetry fundamentals</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L151">OBS02 · Metric types</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS01</strong> · Map one delivery to metrics, logs, traces and an independent reader check.</li><li><strong>OBS02</strong> · Select counters, gauges, histograms and summaries for specific questions. Explain resets and aggregation.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-25-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use a dedicated ServiceAccount. Test allowed and denied actions with kubectl auth can-i.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-26">Next action →</a></p>

<a id="day-26"></a>

**Tue · Day 26 · Which constraint binds?**

<a id="day-26-block-1"></a>

**Block 1 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-25">Day 25 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Test requests, affinity, taints, tolerations and topology spread. Explain a Pending Pod from events.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-26-block-2">Next action →</a></p>

<a id="day-26-block-2"></a>

**Block 2 · Platform operations · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L120">TF03 · Providers, resources and data sources</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L145">TF04 · HCL</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>TF03</strong> · Pin versions, inspect the lock file and distinguish reads from managed objects.</li><li><strong>TF04</strong> · Use types, expressions, functions, comprehensions and stable for_each keys.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-26-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Render and validate two versions. Break one value, inspect rollout status and roll back.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-26-block-3">Next action →</a></p>

<a id="day-26-block-3"></a>

**Block 3 · Access and networking · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L181">OBS03 · Time series and cardinality</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L217">OBS04 · Prometheus architecture</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS03</strong> · Estimate series growth. Move batch IDs from labels into structured events.</li><li><strong>OBS04</strong> · Trace discovery, scrape, ingestion, storage, retention and rule evaluation.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-26-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Apply a namespace Role and RoleBinding. Confirm the workload can run without cluster-wide privileges.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-27">Next action →</a></p>

<a id="day-27"></a>

**Wed · Day 27 · What survives a drain?**

<a id="day-27-block-1"></a>

**Block 1 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-26">Day 26 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use two replicas and a disruption budget. Cordon and drain a disposable worker after checking local storage risks. Uncordon it.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-27-block-2">Next action →</a></p>

<a id="day-27-block-2"></a>

**Block 2 · Platform operations · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L183">TF05 · Dependency graph</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L213">TF06 · Module contracts</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>TF05</strong> · Draw implicit dependencies and inspect ordering, unknown values and cycles.</li><li><strong>TF06</strong> · Validate typed inputs, expose useful outputs and test a rejected input.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-27-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use fleet with verified CSI for PVC work. Compare a StatefulSet identity with a Deployment replica.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-27-block-3">Next action →</a></p>

<a id="day-27-block-3"></a>

**Block 3 · Access and networking · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L257">OBS05 · PromQL</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L294">OBS06 · Exporters and instrumentation</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS05</strong> · Calculate rates, ratios and histogram quantiles. Test empty denominators and absent series.</li><li><strong>OBS06</strong> · Scrape application metrics, Node Exporter and Blackbox Exporter. Compare internal and external evidence.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-27-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> On a profile with a policy-enforcing CNI, deny ingress to web, then allow only the client label.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-28">Next action →</a></p>

<a id="day-28"></a>

**Thu · Day 28 · How long to scale?**

<a id="day-28-block-1"></a>

**Block 1 · Kubernetes · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-27">Day 27 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Inspect a control-plane component and kubelet logs. Recreate a workload from manifests and record the recovery boundary.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-28-block-2">Next action →</a></p>

<a id="day-28-block-2"></a>

**Block 2 · Platform operations · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L238">TF07 · State and identity</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<ul><li><strong>TF07</strong> · Map resource addresses to objects and predict the impact of renaming a key.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-28-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Enable resource metrics. Test HPA with a CPU request and controlled load. Track time to Ready.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-28-block-3">Next action →</a></p>

<a id="day-28-block-3"></a>

**Block 3 · Access and networking · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-28-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Test a permitted client and an unrelated Pod. Explain how DNS, RBAC and network reachability differ.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-29">Next action →</a></p>

<a id="day-29"></a>

**Fri · Day 29 · Integrated rehearsal**

<a id="day-29-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-28">Day 28 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Show what happens when resources or a node become unavailable.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-29-block-2">Next action →</a></p>

<a id="day-29-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-29-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Deploy the chart to a fresh namespace. Diagnose a Pending replica, then restore it. In separate experiments measure a scale-out and a voluntary node disruption. Record any limitation of the local driver or CNI.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-29-block-3">Next action →</a></p>

<a id="day-29-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-29-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-30">Next action →</a></p>

<a id="day-30"></a>

**Sat · Day 30 · Independent assessment**

<a id="day-30-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-29">Day 29 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A capacity worksheet for normal operation, deployment and a lost node. <a href="#day-30-block-2">Next action →</a></p>

<a id="day-30-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-30-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Recover a failed rollout and an unschedulable Pod in 40 minutes. Prove both allowed and denied traffic. If policies are unenforced, fix the lab profile before scoring this exercise.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A capacity worksheet for normal operation, deployment and a lost node. <a href="#day-30-block-3">Next action →</a></p>

<a id="day-30-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-05-lab">Week 05 starting section</a> · <a href="#week-05-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-30-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Keep the chart, resource timeline, access matrix and a short note on what a two-node local cluster cannot demonstrate about managed Kubernetes.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A capacity worksheet for normal operation, deployment and a lost node. <a href="#week-05-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17 · linux systems deep dive</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20 · resource and cloud performance</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/placement-and-eviction/index.html">K06 · placement and eviction</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07 · capacity and autoscaling</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/helm-kustomize-operators/index.html">K13 · helm kustomize operators</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/identity-and-access/index.html">K08 · identity and access</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/network-policy/index.html">K10 · network policy</a>

<a id="week-05-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Calculate the expected slots before running the model. In K06 use an isolated clean multi-node profile. Inspect allocatable resources and scheduled requests. Attempt one deliberately oversized request in a disposable namespace. Do not drain your storage profile.</p>

```bash
python3 homelabs/operations/lab.py placement
minikube profile list
# After creating your own clean profile per the handbook
kubectl --context=fleet-drain get nodes
kubectl --context=fleet-drain describe nodes
```

### Evidence and interpretation

<p>Expected slots are 2, 3 and 2. The last case concentrates all capacity on one survivor. Save a scheduler event and record an additional constraint omitted from the model. Remove only your exercise workload and restore the original scheduling state.</p>

<a id="week-05-pass"></a>

### Assessment

Present the sustainable rate, placement assumptions, correlated failure and backlog calculation. Use a scheduler event or a live throughput observation to show one place where the model is incomplete.

The next problem is deciding how early to wake someone when the measured margin disappears.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-06)

<a id="week-06"></a>

## 06 · Alert design and error-budget burn

**Which failure calls for someone to act now, and which belongs in the next workday?**

**This week’s result** · An actionable page, a slower ticket and a test for missing telemetry.

<a id="week-06-theory"></a>

### From an objective to a response

<p><strong>Decision:</strong> Page on confirmed deadline loss when there is immediate action; route sustained coverage loss to the owner who can restore verification. At 21 misses, 4,299/4,320 = 99.5139%; at 22, 4,298/4,320 = 99.4907%. In six windows, four good and two proven bad gives exact 4/6. Four good, one bad and one unknown still proves only 4/6, but coverage is 5/6 and actual success could be 5/6. Reconcile the unknown rather than turning it into success or claiming a proven failure.</p>

<p>Start with the action an on-call engineer can take. A missing settlement interval may be replayable for the next 20 minutes. If detecting the miss takes 12 minutes, acknowledgment takes five and diagnosis takes eight, the replay opportunity has already closed. A technically accurate alert can still be operationally useless. Shorten the observation path, automate a safe action or extend the recovery window.</p>

#### Derive a burn threshold

<p>Burn rate compares the observed bad fraction with the allowed bad fraction. At 1×, sustained performance would spend exactly the period’s budget. At 4×, it would spend that amount in one quarter of the period. The estimate assumes a representative event rate and error mix.</p>

<p>For a 30-day period there are 720 hours. Suppose the team chooses to intervene after consuming 2% of its total error budget in one hour. Under uniform event volume, the burn threshold is 0.02 × 720 / 1 = 14.4. For a 99.5% objective that corresponds to a bad fraction of 14.4 × 0.005 = 7.2%. This is a sample policy choice. Its consequence matters more than memorizing the number.</p>

<p>A long window asks whether the accumulated cost is material. A short window asks whether the problem is still happening. For a high-volume service you might require both a one-hour and five-minute estimate above the chosen burn threshold. If an old incident dominates the hour but the last five minutes are clean, the pair can clear earlier. A slower pair can identify a persistent low defect rate. Validate every threshold against historical incidents before relying on it.</p>

#### Sparse data changes the design

<table><thead><tr><th>Observation</th><th>Calculation</th><th>Interpretation</th></tr></thead><tbody>
<tr><td>One bad out of six closed windows</td><td>16.67% bad, about 33.3× burn</td><td>A single batch dominates the hour</td></tr>
<tr><td>No opportunity closed in five minutes</td><td>0 divided by 0</td><td>Insufficient evidence</td></tr>
<tr><td>Two missed deadlines in a row</td><td>Two named intervals require recovery</td><td>Page if an operator can still mitigate</td></tr>
<tr><td>No scrape from the verifier</td><td>Coverage lost</td><td>Use a separate observer-health response</td></tr>
</tbody></table>

<p>A five-minute confirmation window can be empty for a ten-minute schedule. Treating the empty window as healthy suppresses a real problem. Treating it as failure pages repeatedly on normal silence. Evaluate the most recent closed interval against its deadline. Maintain an independent signal that the scheduler and verifier themselves are operating.</p>

#### Measure alert quality

<p>Replay ten known incidents. Suppose eight triggered a timely page, two escaped and four unrelated pages fired. With one page per detected incident, recall is 8/10 and precision is 8/12. Group related alerts by incident before interpreting these measures. Also measure detection delay and reset delay. Repeated reminders for one issue can dominate a shift even with excellent recall.</p>

<p>The receiver should learn the affected interval, consumer impact, remaining mitigation time and first safe action. Route a single missed low-priority historical backfill to a ticket if waiting has no consequence. An alert that cannot name an action is a candidate for a dashboard or removal.</p>

### Check the alert against your original contract

<p>A checker sees five returned batches. Four are good and one is malformed. The independent schedule expected six. A success ratio calculated from observed attempts gives 4/5. The consumer experienced 4/6. Define the denominator before selecting a metrics backend.</p>

#### Write the specification

<p>For each source and UTC ten-minute interval, one correct output must be visible strictly before the next interval starts. Allow identical retries before publication, reject conflicting outputs and count missing, late, duplicate or wrong deliveries once per expected interval. Evaluate only closed intervals. When the observer itself is unavailable, surface an unknown classification with a separate coverage alert and a documented reconciliation policy.</p>

<p>For a 99.5% target over 30 complete days, 30 × 24 × 6 = 4320 windows. The fractional budget is 21.6. At most 21 whole failures satisfy the objective. A correction after the deadline repairs the data but the original failure remains in the historical ledger. Track eventual recovery separately.</p>

#### Test an alert with a sustained failure

<p>Burn rate equals observed bad fraction divided by the permitted fraction. A 2% failure rate against 0.5% allowed burns at 4×. If sustained across a fresh period, it spends a full 30-day budget in 7.5 days. For a sparse series a single failed ten-minute batch is one of only six observations per hour. Avoid treating a five-minute sample with no closed windows as 100% success. Consider paging on an actionable deadline breach and using longer windows for trend decisions.</p>

#### Check your reasoning

<p>At 10:11 the 10:00 output is absent and the independent verifier has missed every scrape since 10:04. Can you assert the producer failed?</p>

<details class="solution"><summary>Compare your answer</summary><p>You have an evidence failure and possible delivery impact. Check the reader path independently, protect the replay deadline and recover the verifier. Record unknown coverage separately. Do not fabricate a producer failure from a monitoring gap.</p></details>

[Further reading](https://sre.google/workbook/alerting-on-slos/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Design an on-call response**

Reuse week 2’s six keys and the 20-minute recovery opportunity from this lesson. For each non-good outcome decide whether to page, ticket or collect more evidence. Subtract acknowledgement and diagnosis time to obtain the last useful alert time. Stop the observer and verify that the on-call engineer can tell lost coverage from a real missing batch.

<a id="day-31"></a>

**Mon · Day 31 · What should you measure?**

<a id="day-31-block-1"></a>

**Block 1 · Observability · 2 h**

<p><strong>Start:</strong> <a href="#week-06-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L332">OBS07 · Grafana</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS07</strong> · Build a dashboard for demand, errors, latency, saturation, freshness and coverage.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-30">Day 30 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Define counters for completed and invalid batches, a duration histogram and a last-success timestamp.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-31-block-2">Next action →</a></p>

<a id="day-31-block-2"></a>

**Block 2 · Logs and traces · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L404">OBS09 · Structured logs</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS09</strong> · Correlate UTC timestamps, source, interval, attempt, stage and result across components.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-31-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Emit structured logs with batch ID, attempt, stage, status and duration. Keep batch ID out of metric labels.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-31-block-3">Next action →</a></p>

<a id="day-31-block-3"></a>

**Block 3 · AWS and SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L77">AWS01 · Regions and Availability Zones</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L106">AWS02 · IAM and STS</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS01</strong> · Mark shared dependencies and trace the impact of losing one zone.</li><li><strong>AWS02</strong> · Trace role assumption, temporary credentials and effective permissions to a single object.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-31-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a contract for a batch due every ten minutes. Use an independent schedule to identify expected windows.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-32">Next action →</a></p>

<a id="day-32"></a>

**Tue · Day 32 · Where is the denominator?**

<a id="day-32-block-1"></a>

**Block 1 · Observability · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L471">OBS11 · Loki</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS11</strong> · Collect logs, choose bounded labels and use LogQL to isolate an affected interval.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-31">Day 31 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Expose metrics via a small Python wrapper around the checker. Scrape with Prometheus and inspect targets.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-32-block-2">Next action →</a></p>

<a id="day-32-block-2"></a>

**Block 2 · Logs and traces · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L514">OBS12 · Distributed tracing</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS12</strong> · Propagate context through HTTP and link asynchronous producer and consumer operations.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-32-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Join client and worker events by ID. Practice filtering timestamps and errors with jq and kubectl logs.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-32-block-3">Next action →</a></p>

<a id="day-32-block-3"></a>

**Block 3 · AWS and SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L149">AWS04 · VPC design</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L168">AWS05 · Internet and private access</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS04</strong> · Allocate CIDRs and subnets. Derive the route taken in each direction.</li><li><strong>AWS05</strong> · Compare Internet Gateway, NAT and VPC endpoint paths and recurring costs.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-32-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Create a CronJob and separate verifier. Count empty windows and duplicated reports explicitly.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-33">Next action →</a></p>

<a id="day-33"></a>

**Wed · Day 33 · What does silence mean?**

<a id="day-33-block-1"></a>

**Block 1 · Observability · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L546">OBS13 · OpenTelemetry</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS13</strong> · Instrument a Python worker and configure Collector receivers, processors, sampling and exporters.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-32">Day 32 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write PromQL for rates, histogram percentiles, elapsed time since success and missing series.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-33-block-2">Next action →</a></p>

<a id="day-33-block-2"></a>

**Block 2 · Logs and traces · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-33-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Instrument the wrapper or a small sample app with OpenTelemetry. Follow a trace through two operations.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-33-block-3">Next action →</a></p>

<a id="day-33-block-3"></a>

**Block 3 · AWS and SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L185">AWS06 · Traffic filtering</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L205">AWS07 · DNS and balancing</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS06</strong> · Explain a denied connection using security groups, network ACLs and return traffic.</li><li><strong>AWS07</strong> · Trace Route 53, load balancer, target health and the application listener.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-33-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Simulate an idle source, stopped exporter and failed batch. Give each condition a distinct diagnosis.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-34">Next action →</a></p>

<a id="day-34"></a>

**Thu · Day 34 · Is the page actionable?**

<a id="day-34-block-1"></a>

**Block 1 · Observability · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L369">OBS08 · Alertmanager</a> · <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L688">OBS17 · SLIs and burn alerts</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS08</strong> · Route, group, deduplicate and inhibit alerts. Rehearse firing and recovery locally.</li><li><strong>OBS17</strong> · Count closed intervals independently. Compare a direct sparse deadline alert with multiwindow burn alerts.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-33">Day 33 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build a Grafana dashboard showing throughput, delay, failures, available replicas and resource saturation.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-34-block-2">Next action →</a></p>

<a id="day-34-block-2"></a>

**Block 2 · Logs and traces · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-34-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare a slow fetch with a slow check. Identify the missing context when a trace ends early.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-34-block-3">Next action →</a></p>

<a id="day-34-block-3"></a>

**Block 3 · SRE · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-34-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Test one actionable alert and route it to a local receiver. Document the first three checks.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-35">Next action →</a></p>

<a id="day-35"></a>

**Fri · Day 35 · Integrated rehearsal**

<a id="day-35-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-34">Day 34 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. All dashboards can look green while a batch is missing.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-35-block-2">Next action →</a></p>

<a id="day-35-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-35-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Reconcile the six supplied windows (or run them live). Compare the observed bad bytes and absent output with a second run in which the reader itself is down. Trace the supplied failed read from DNS through route, S3 and KMS; identify the first failed layer.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-35-block-3">Next action →</a></p>

<a id="day-35-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-35-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-36">Next action →</a></p>

<a id="day-36"></a>

**Sat · Day 36 · Independent assessment**

<a id="day-36-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-35">Day 35 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An actionable page, a slower ticket and a test for missing telemetry. <a href="#day-36-block-2">Next action →</a></p>

<a id="day-36-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-36-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> With the remaining four windows good, reconcile 4/6 from the independent schedule. Explain why a counter of completed attempts gives the wrong denominator. Demonstrate a missing-metrics alert separately.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An actionable page, a slower ticket and a test for missing telemetry. <a href="#day-36-block-3">Next action →</a></p>

<a id="day-36-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-06-lab">Week 06 starting section</a> · <a href="#week-06-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-36-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Save the dashboard, queries, sample trace, six-window ledger and an alert runbook. This closes the operations rotation.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An actionable page, a slower ticket and a test for missing telemetry. <a href="#week-06-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/24-monitoring-and-alerting.html">L24 · monitoring and alerting</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07 · capacity and autoscaling</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17 · pipeline recovery</a>

<a id="week-06-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Inspect the six-window ledger. Start the server in a separate terminal, then fetch its fixed snapshot. The gauges describe a closed set. Do not apply rate() to these gauges. After recording the baseline, set rows[3] = [(expected[3], GOOD)] in a scratch copy of baseline() before its return. Rerun the ledger. Expect three good, one invalid, one late and one missing. Restore the original fixture before the Prometheus exercise.</p>

```bash
python3 homelabs/operations/lab.py ledger
python3 homelabs/operations/lab.py serve
# Terminal B
curl -fsS http://127.0.0.1:8765/metrics
```

### Evidence and interpretation

<p>Recover 4 good, 1 invalid and 1 missing. A value at the exclusive deadline is late if otherwise correct. Stop the observer and show the difference between a failed scrape and a zero count. Draft an alert with an owner, suspected impact, immediate action and clear condition.</p>

### Live extension · Prometheus on the same VM

<p>Use a local Prometheus binary and promtool. Start the observer first. In a second terminal at the repository root, check the configuration and use an isolated local data directory. Keep the server and observer on the same host loopback interface. A container's own loopback has a different meaning.</p>

```bash
promtool check rules homelabs/metrics/rules.yml
promtool check config homelabs/metrics/prometheus.yml
store=$(mktemp -d) || exit 1
prometheus --config.file=homelabs/metrics/prometheus.yml --storage.tsdb.path="$store" --web.listen-address=127.0.0.1:9090
```

<p>Open the local Prometheus expression browser. Query <code>lab:delivery_good_fraction</code>, <code>up{job=&quot;batch-observer&quot;}</code> and <code>ALERTS{alertstate=&quot;firing&quot;}</code>. Allow for scraping, evaluation and the configured hold period. Expect a fraction near 0.667 and a missing-window alert. Stop the Python observer, wait for the separate unreachable alert and record the transition. Restart the observer, then stop both processes. The synthetic missing window stays missing across restarts. These rules exercise local alert state without paging anyone.</p>

<a id="week-06-pass"></a>

### Assessment

Write the alert condition, owner, time to act, initial check and clear condition. Demonstrate an invalid batch, an absent batch and a stopped observer. Explain why each requires a different response.

An alert tells the operator to act. Next, identify which dependencies must be restored and how quickly.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-07)

<a id="week-07"></a>

## 07 · Dependency design and disaster recovery

**Which part of the service can you lose and still meet the recovery objectives?**

**This week’s result** · A dependency map with recovery order, assumptions and two measured recovery objectives.

<a id="week-07-theory"></a>

### Separate the live path from the recovery path

<p><strong>Decision:</strong> Approve R07 only if the verified recovery can meet both targets. A disruption at 14:00, verified first usable recovery at 14:12, and two subsequent validations ending 14:31 give 12 minutes to first verified recovery and 31 minutes to release confidence. If 14:12 was just a process-ready signal, the recovery clock is still running. A restorable 13:35 snapshot does not meet 10-minute RPO unless durable retained inputs close the gap.</p>

<p>A local lab can prove a decision rule and still leave cloud behavior unknown. Start by writing down the path from a workload identity to a specific object. Separate service discovery, network path, identity, authorization, encryption permissions and application mapping. Verification becomes easier when each test changes only one premise.</p>

#### Find the first missing dependency

<p>For a Pod reading an encrypted S3 object, ask which regional endpoint its name resolves to, what route and network controls apply, which role the application obtained, which object action and resource it requested and whether key access is permitted. An HTTP authorization response demonstrates a responding endpoint. It cannot by itself identify the failing policy or prove the intended role was used. Record a sanitized request identifier and the effective identity in authorized tests.</p>

<p>A mock plan can catch a typo in a resource name and validate an expected prefix. It cannot establish effective policy evaluation, provider behavior or device reachability. Keep evidence from design review, local validation and a real account in separate columns.</p>

#### RTO and RPO answer different questions

<p>A recovery time objective bounds the intended service interruption. A recovery point objective bounds tolerable data loss measured back from failure. At 14:00 you lose a service with a usable snapshot at 13:35. Restoring by 14:12 reaches a 15-minute time objective if user validation finishes by then. The 25-minute potential loss misses a ten-minute point objective unless a replay source closes the gap. Measure the age of the recovered records after reconciliation.</p>

### Start with a recovery scenario

<p>Suppose the compute cluster is healthy but the latest storage credentials cannot read the manifest. The application retries until its deadline. Replacing compute would reproduce exactly the same denial. Begin a dependency map at the consumer and work backward through publication, storage, identity, network and the source. Mark each edge as required immediately, deferrable or replaceable. A dashboard can display the last verified interval with an age warning. A settlement writer may have to stop entirely.</p>

<p>Separate the data path that serves existing requests from the control path that creates replacements. A running replica might continue during a control-plane outage. Scaling out or rolling back may then be impossible. Ask which recovery step depends on the failed component. Keep a minimal offline runbook and a known-good manifest outside the system it repairs.</p>

#### Budget the critical path

<table><thead><tr><th>Recovery task</th><th>Duration</th><th>Must wait for</th></tr></thead><tbody>
<tr><td>Detect and decide</td><td>3 min</td><td>Impact begins</td></tr>
<tr><td>Restore store</td><td>8 min</td><td>Decision</td></tr>
<tr><td>Prepare replacement workers</td><td>5 min</td><td>Decision</td></tr>
<tr><td>Replay and reconcile</td><td>4 min</td><td>Both branches ready</td></tr>
<tr><td>Verify from the reader</td><td>2 min</td><td>Reconciliation</td></tr>
</tbody></table>

<p>If the store and workers can be prepared in parallel, the forecast is 3 + max(8, 5) + 4 + 2 = 17 minutes. Adding the tasks serially gives 22. A 15-minute objective still fails even with perfect overlap. Reducing worker startup from five minutes to two saves nothing on the current critical path. Reducing store recovery to six minutes saves two. Test the assumption that worker initialization can proceed before the store is available.</p>

#### Test actual data loss

<p>The last snapshot is often earlier than the last recoverable write. Determine how far an independent log can advance the restored state. If a log segment is missing, later records may still exist while a contiguous prefix cannot be reconstructed. Report both the latest contiguous verified interval and specific outstanding keys. An empty backlog can also mean a queue was lost entirely.</p>

<p>Estimate recovery point using the business timestamps of durable outputs after replay. If the failure occurs at 14:00 and the latest complete recoverable interval ends at 13:55, the observed gap is five minutes. If 13:30 is absent, disclose that historical gap too. Time since the most recent row alone can conceal it.</p>

#### Compare investments

<p>A cold rebuild minimizes idle cost and lengthens preparation. A warm standby shortens that step, while continuous replication can copy bad updates immediately. Preserve independently restorable history and rehearse a logical corruption case separately from a lost-node case.</p>

#### Check your reasoning

<p>The restore meets the time objective and row counts match, but one source is absent and another source is duplicated. Is the recovery complete?</p>

<details class="solution"><summary>Compare your answer</summary><p>No. The validation condition was too weak. Compare the expected business keys with actual keys in both directions, verify amounts and spot-check the consumer path. Include this validation time in the measured interruption.</p></details>

[Further reading](https://sre.google/sre-book/reliable-product-launches/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Rehearse the critical path**

Begin with the alert delay from week 6. Replace the three-minute detection and decision estimate in the recovery table with that delay plus the time you need to decide. Time a local recovery using the week 4 routing fault. Label the steps you measured and the storage times you still assume. Keep this target for week 10.

<a id="day-37"></a>

**Mon · Day 37 · Which dependencies are critical?**

<a id="day-37-block-1"></a>

**Block 1 · AWS · 2 h**

<p><strong>Start:</strong> <a href="#week-07-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L240">AWS09 · EBS, EFS and S3</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L259">AWS10 · EKS, ECS and Fargate</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS09</strong> · Choose block, shared file or object storage by durability, access scope and recovery needs.</li><li><strong>AWS10</strong> · Compare scheduling, workload identity, networking and operational ownership for the worker.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-36">Day 36 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Map the platform to VPC, EKS, ECR, S3, RDS and CloudWatch. Justify each boundary and compare ECS for the worker.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-37-block-2">Next action →</a></p>

<a id="day-37-block-2"></a>

**Block 2 · Terraform · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L263">TF08 · Remote state and locking</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L303">TF09 · Module composition</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>TF08</strong> · Design a versioned backend and rehearse concurrent-writer handling in an isolated environment.</li><li><strong>TF09</strong> · Compose networking, IAM, S3, EKS, PostgreSQL and monitoring interfaces. Implement the storage and identity slice first.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-37-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Practice init, fmt, validate and plan on a local exercise. Learn providers, resource addresses and dependencies.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-37-block-3">Next action →</a></p>

<a id="day-37-block-3"></a>

**Block 3 · Pipeline design · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L41">CI01 · Git internals</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L67">CI02 · Integration strategies</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>CI01</strong> · Trace commits, trees, refs, tags and detached HEAD through a release.</li><li><strong>CI02</strong> · Model a single main branch, selective promotion, grouped changes and a hotfix.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-37-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Start one change record for the proposed move from reports/v1/ to reports/v2/. Bind the baseline fixture, reviewed source revision and rollback revision. Record what is excluded; do not create or push a branch.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-38">Next action →</a></p>

<a id="day-38"></a>

**Tue · Day 38 · Can the worker reach storage?**

<a id="day-38-block-1"></a>

**Block 1 · AWS · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L298">AWS12 · RDS and Aurora</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L333">AWS14 · CloudWatch and CloudTrail</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS12</strong> · Distinguish failover, replicas and point-in-time recovery. Define the client reconnection test.</li><li><strong>AWS14</strong> · Correlate a workload metric with an API audit event and record the unanswered questions.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-37">Day 37 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Plan two availability zones, private subnets, route tables, security groups, endpoints and outbound access.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-38-block-2">Next action →</a></p>

<a id="day-38-block-2"></a>

**Block 2 · Terraform · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L332">TF10 · Environment isolation</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L362">TF11 · Lifecycle and replacement</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>TF10</strong> · Separate DEV and PROD inputs, state ownership and credentials.</li><li><strong>TF11</strong> · Inspect a replacement plan and explain when lifecycle settings help or hide risk.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-38-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a small module with typed variables, locals, outputs and validation. Pin provider versions and retain the lock file.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-38-block-3">Next action →</a></p>

<a id="day-38-block-3"></a>

**Block 3 · Pipeline checks · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L93">CI03 · Continuous integration</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L118">CI04 · Reproducible builds</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>CI03</strong> · Define triggers, dependencies, failure handling and required checks.</li><li><strong>CI04</strong> · Pin dependencies and compare outputs from two clean builds.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-38-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Draw this case’s pipeline: plan, validate request scope, build and test, approve, then promote the exact reviewed artifact. Record one negative gate and how a rerun could produce different bytes.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-39">Next action →</a></p>

<a id="day-39"></a>

**Wed · Day 39 · Which identity grants access?**

<a id="day-39-block-1"></a>

**Block 1 · AWS · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L353">AWS15 · KMS and Secrets Manager</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS15</strong> · Trace key authorization and design secret rotation with a working rollback.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-38">Day 38 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Trace identity from a workload to an S3 prefix. Model IAM roles, bucket policy, encryption and KMS permissions.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-39-block-2">Next action →</a></p>

<a id="day-39-block-2"></a>

**Block 2 · Terraform · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L391">TF12 · Import and refactoring</a> · <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L416">TF13 · Drift</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>TF12</strong> · Move an address without recreation. Compare import, moved blocks and a replacement.</li><li><strong>TF13</strong> · Introduce a controlled discrepancy and choose whether to reconcile configuration or actual state.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-39-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Model a private S3 bucket, public-access controls and scoped access. Use mock-provider tests with synthetic identifiers.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-39-block-3">Next action →</a></p>

<a id="day-39-block-3"></a>

**Block 3 · Immutable artifact · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L143">CI05 · Container images</a> · <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L705">DK19 · Registries and delivery</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L171">CI06 · Artifact identity</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>CI05</strong> · Use a multi-stage build, inspect layers and run as a non-root user.</li><li><strong>DK19</strong> · Compare tags, manifests, image IDs and digests. Record, transport and verify an immutable candidate. Preserve a rollback target.</li><li><strong>CI06</strong> · Record immutable digests, build provenance, registry retention and rollback availability.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-39-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build the checker image locally if Docker is available. Record image ID and an archive checksum; distinguish both from a registry manifest digest. Bind the body contract test to that identity and retain the previous image.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-40">Next action →</a></p>

<a id="day-40"></a>

**Thu · Day 40 · How would you recover?**

<a id="day-40-block-1"></a>

**Block 1 · AWS · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L398">AWS16 · High availability and recovery</a> · <a href="https://github.com/fefzoman/aws-learn/blob/96c837c56d08fc3d60461b377325144c6cf49fe9/index.html#L432">AWS18 · Cost and operation</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>AWS16</strong> · Budget detection, failover, replay and validation against recovery time and data-loss targets.</li><li><strong>AWS18</strong> · Estimate idle compute, NAT, storage, transfer and logging costs. Compare two designs.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-39">Day 39 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare backup, availability and recovery choices. Identify recurring compute, NAT, storage and logging costs.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-40-block-2">Next action →</a></p>

<a id="day-40-block-2"></a>

**Block 2 · Terraform · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L441">TF14 · Tests and mocks</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>TF14</strong> · Catch an invalid prefix and an overly broad synthetic permission with separate assertions.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-40-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Practice a state-safe refactor with moved blocks in a disposable local exercise. Explain drift, remote state and locking.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-40-block-3">Next action →</a></p>

<a id="day-40-block-3"></a>

**Block 3 · Approval · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L197">CI07 · GitHub Actions</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L252">CI09 · Quality gates</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<ul><li><strong>CI07</strong> · Build a workflow with jobs, runners, permissions, artifacts and environment approval.</li><li><strong>CI09</strong> · Exercise C fixtures, Python tests, Helm rendering and Terraform validation. Block a bad candidate.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-40-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Assemble the same case’s reviewed plan, exact principal/action/resource/key decision and artifact record. Have a peer approve, or record a simulated approval, only after a deliberately bad fixture stops promotion.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-41">Next action →</a></p>

<a id="day-41"></a>

**Fri · Day 41 · Integrated rehearsal**

<a id="day-41-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-40">Day 40 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Map the local system to infrastructure you can explain and reproduce.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-41-block-2">Next action →</a></p>

<a id="day-41-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-41-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the provider-free R07 candidate plan, then test a wrong prefix and denied key. Tie the independent fixture receipt to the exact same artifact from Thursday; HOLD if the image is blocked.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-41-block-3">Next action →</a></p>

<a id="day-41-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-41-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-42">Next action →</a></p>

<a id="day-42"></a>

**Sat · Day 42 · Independent assessment**

<a id="day-42-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-41">Day 41 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A dependency map with recovery order, assumptions and two measured recovery objectives. <a href="#day-42-block-2">Next action →</a></p>

<a id="day-42-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-42-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Explain the complete AWS path without notes. Show passing and failing tests and distinguish what requires a live account, including effective permissions, connectivity and service-managed behavior.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A dependency map with recovery order, assumptions and two measured recovery objectives. <a href="#day-42-block-3">Next action →</a></p>

<a id="day-42-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-07-lab">Week 07 starting section</a> · <a href="#week-07-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-42-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Submit the single R07 plan, exact permission decision, recovery map, artifact identity and approval or HOLD. Record which evidence is simulated. Carry this unchanged packet into Week 8.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A dependency map with recovery order, assumptions and two measured recovery objectives. <a href="#week-07-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html">L10 · networking</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/23-storage-and-file-service-operations.html">L23 · storage and file service operations</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/identity-and-access/index.html">K08 · identity and access</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12 · persistent storage</a>

<a id="week-07-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p><strong>Change R07:</strong> Move inventory publication from <code>reports/v1/inventory/</code> to <code>reports/v2/inventory/</code>, keeping the reader's old path until validation finishes. Carry one record through all 23 excerpts. Do not deploy to AWS, use credentials, or approve an unrelated release.</p>

```bash
mkdir -p local-evidence
python3 homelabs/operations/lab.py cloud
terraform -chdir=homelabs/platform init -backend=false
terraform -chdir=homelabs/platform validate
terraform -chdir=homelabs/platform test
terraform -chdir=homelabs/platform plan -var=layout=v2 -out=../../local-evidence/r07.tfplan
terraform -chdir=homelabs/platform show ../../local-evidence/r07.tfplan
terraform -chdir=homelabs/platform show -json ../../local-evidence/r07.tfplan > local-evidence/r07-plan.json
python3 homelabs/operations/lab.py scope --plan-json local-evidence/r07-plan.json
make observer-test
```

### Submit one approval packet

<ol>
<li><strong>Plan:</strong> Diff v1 and v2. State owner, lock, separate environment and rollback target. Attach the saved plan and its SHA-256 checksum; approve the exact plan, not a rerun. The provider-free plan changes a contract output only.</li>
<li><strong>Permission:</strong> For the synthetic <code>inventory-reader</code>, permit <code>s3:GetObject</code> only below <code>reports/v2/inventory/</code> on the named lab bucket and decrypt only through the expected <code>inventory-key</code>. Test a wrong prefix and a denied key in the decision table. A successful route is not an allow decision. Map failover, backup, replay, reconnection and cost before removing the previous read path. The candidate decision must be true and the previous-prefix, wrong-key and write requests false for the candidate identity; model the old reader as a separate retained path.</li>
<li><strong>Artifact:</strong> On your disposable Docker engine build <code>docker build -t sre-r07:lab homelabs/foundations</code>. Record <code>docker image inspect sre-r07:lab --format '{{.Id}}'</code>; run the fixture check against that exact ID. Use <code>docker save -o local-evidence/r07-image.tar sre-r07:lab</code> and record its SHA-256. No registry push. If Docker is missing, hash the authored Dockerfile, C source and test receipt as source evidence; mark image BLOCKED, not verified.</li>
<li><strong>Approval:</strong> Attach the exact artifact ID, source revision, fixture evidence, plan hash, permission decision and previous artifact. Record explicit peer or simulated sign-off only when every required check passes. Otherwise HOLD. Reuse this record for Week 8; roll back by identity and reconcile from the independent reader.</li>
</ol>

<p>Run <code>make -C homelabs/foundations all</code> before the standalone observer target if the C checker has not been built. Clean up only your saved plan/archive and lab-owned image when finished.</p>

<a id="week-07-pass"></a>

### Assessment

Draw serial and parallel steps for a lost store. Identify the critical path, test one restore assumption and state which claims still require a live AWS environment.

You can now reason about a dependency failure. Next, consider the failure the team introduces by shipping a change.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-08)

<a id="week-08"></a>

## 08 · Release engineering and canary analysis

**How can you expose a change to enough real work while bounding its consequences?**

**This week’s result** · A release decision containing candidate identity, promotion evidence and a rollback plan.

<a id="week-08-theory"></a>

### Design the comparison before rollout

<p><strong>Decision:</strong> Freeze expansion on missing independent checks; abort on confirmed bad data. Ten percent of traffic is not ten percent of stored effects if every canary writes to one shared object. Give the candidate a separate verification path. Expand the data shape, read both forms and backfill by key before switching writes; defer destructive cleanup until old consumers are gone. Rolling back an image cannot undo an incompatible write.</p>

<p>A candidate changes how duplicate records are detected. The production baseline processes every source. The canary receives only one small, unusually clean source. A low canary error rate says little about input containing late corrections or repeated identifiers. Match observations by source type, batch size and time of day. For deterministic transformations, feed identical input to isolated copies and compare their resulting records directly. Prevent the shadow path from publishing a second live result.</p>

#### Estimate exposure

<p>A service has one scheduled interval every ten minutes. A 5% traffic split over one hour receives 0.3 expected intervals. Under independent random assignment, the probability of seeing no candidate intervals at all is 0.95 raised to the sixth power, about 73.5%. Six clean production intervals alongside no candidate evidence cannot justify promotion. Select a known bounded cohort or replay a representative fixture set, then verify real work.</p>

<p>Even observing zero failures in 30 independent trials offers limited confidence. If the true failure probability were 5%, the chance of seeing zero is 0.95 raised to the thirtieth power, about 21.5%. Correlated trials offer less information. Combine representative samples with hard invariants, explicit minimum evidence and a hold state for insufficient samples.</p>

#### Decide before looking at the result

<table><thead><tr><th>Evidence</th><th>Decision</th><th>Next action</th></tr></thead><tbody>
<tr><td>Candidate returns different valid ordering</td><td>Compare by contract</td><td>Ignore order only if explicitly irrelevant</td></tr>
<tr><td>Known duplicate emitted as complete</td><td>Stop</td><td>Quarantine affected keys and verify previous build</td></tr>
<tr><td>Zero comparable samples</td><td>Hold</td><td>Obtain representative input</td></tr>
<tr><td>All invariants pass and agreed margin holds</td><td>Expand one stage</td><td>Continue observing and preserve rollback</td></tr>
</tbody></table>

<p>A performance regression requires comparable distributions and an agreed tolerance. A verified integrity violation can be decisive on one sample. Tie each gate to the service promise. The failure budget may tolerate a small number of late deliveries, while a corrupted published amount is prohibited.</p>

#### Make rollback possible before deploying

<p>For a schema change, first add a compatible field. Deploy code that can read the old and new forms. Backfill under bounded load and reconcile records. Switch reads only after verifying coverage. Remove the old field after the rollback window closes. If a producer writes an incompatible representation too soon, the previous executable may start successfully and silently interpret data incorrectly.</p>

<p>Record the previous artifact, configuration identity, schema range and safe data-repair procedure together. A rollback to a compatible version and a forward repair are separate options. Prefer the fastest reversible action supported by evidence. Stop harmful writes first if both versions can produce damage.</p>

### Tie the decision to a deployable artifact

<p>A release decision answers three questions. Which exact artifact and configuration were exercised? Which users or intervals would observe a failure? Which change restores the last verified behavior? Put the answers in the manifest before rollout. A tag is a name. Record the content identity, the source commit, compatible schema and deployment inputs as well.</p>

#### Make the comparison meaningful

<p>For a selective release, assemble the intended candidate from the current production baseline and the selected changes. CI must test that combination. A passing development build may also contain unrelated changes. Promote the candidate tested in staging. If rebuilding is unavoidable, verify the new artifact independently.</p>

<p>A canary is an experiment with a baseline, a bounded population, explicit metrics and a decision rule. At one batch per ten minutes, a five-minute window can finish without a single observation. Require enough observations and exercise known malformed inputs. Compare like sources and intervals. If the canary performs writes, isolate its outputs or make them idempotent before replaying live-like inputs.</p>

#### Recover the data too

<p>An image rollback reverses code selection. It cannot retract a corrupt row or revive a dropped column. Preserve compatible schema until the rollback window closes. Freeze affected writes, identify the first bad batch, restore the previous artifact and replay the affected keys under the original identity. Confirm two new good deliveries before declaring recovery.</p>

#### Check your reasoning

<p>The candidate payload has a different hash because the rows are reordered. The agreed contract allows any order. Should the gate fail?</p>

<details class="solution"><summary>Compare your answer</summary><p>Treat byte identity and semantic correctness as separate checks. Verify the deployed bytes match the tested candidate. Then compare the output as an exact multiset. Reject altered multiplicities. Accept reordered equivalent records if all other conditions hold.</p></details>

[Further reading](https://sre.google/workbook/canarying-releases/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Write a promotion rule**

Take your week 7 dependency map and mark which backwards-incompatible change could block rollback. Copy the release template. Evaluate three runs against your decision rule before you promote anything. First use zero candidate observations. Then run the invalid and valid fixture cases. Distinguish HOLD from a proven failure and record the last safe artifact.

<a id="day-43"></a>

**Mon · Day 43 · What enters a release?**

<a id="day-43-block-1"></a>

**Block 1 · CI/CD · 2 h**

<p><strong>Start:</strong> <a href="#week-08-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L286">CI10 · Environment promotion</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L315">CI11 · Release manifest and versioning</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI10</strong> · Deploy main automatically to DEV and promote reviewed artifacts to prod-sim.</li><li><strong>CI11</strong> · Record eligible PRs, dependencies, source revisions, tested digest, configuration and release tag.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-42">Day 42 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Start from the R07 approval packet. Apply the local release gate to correct, corrupt and unknown evidence. Bind the hold or promote decision to the R07 artifact, never a rebuild.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-43-block-2">Next action →</a></p>

<a id="day-43-block-2"></a>

**Block 2 · Terraform and security · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L471">TF15 · Secrets and access</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>TF15</strong> · Inspect exposure through outputs, plans, logs and state using dummy values only.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-43-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Separate development and production inputs and state. Review a sample plan for unintended replacements.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-43-block-3">Next action →</a></p>

<a id="day-43-block-3"></a>

**Block 3 · Kubernetes delivery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/docker-learn/blob/fb7e1d90ae4d18d4c2f09e30512092d33a84dbdd/index.html#L735">DK20 · Runtime hardening and provenance</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>DK20</strong> · Run non-root with a read-only root filesystem, minimal capabilities and explicit writable paths. Review dependencies, SBOM, scan evidence and image verification.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-43-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Create isolated dev and prod-sim namespaces. Deploy the last good chart to each.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-44">Next action →</a></p>

<a id="day-44"></a>

**Tue · Day 44 · Can the gate stop a defect?**

<a id="day-44-block-1"></a>

**Block 1 · CI/CD · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L346">CI12 · Deployment patterns</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI12</strong> · Compare rolling, blue-green and canary exposure, sample sufficiency and rollback triggers.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-43">Day 43 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Introduce a failing fixture and verify the checks stop the release. Save test reports and build metadata.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-44-block-2">Next action →</a></p>

<a id="day-44-block-2"></a>

**Block 2 · Terraform and security · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L494">TF16 · CI/CD integration</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>TF16</strong> · Review a saved plan, gate approval and bind application of the plan to its reviewed inputs.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-44-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Design short-lived CI identity with scoped trust. Keep cloud secrets out of the local exercise.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-44-block-3">Next action →</a></p>

<a id="day-44-block-3"></a>

**Block 3 · Kubernetes delivery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L378">CI13 · Helm delivery</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI13</strong> · Review resolved values, rendered resources, rollout status and rollback history.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-44-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare rolling update with a small parallel canary. Route test traffic explicitly to each version.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-45">Next action →</a></p>

<a id="day-45"></a>

**Wed · Day 45 · Which bytes were tested?**

<a id="day-45-block-1"></a>

**Block 1 · CI/CD · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L421">CI14 · GitOps and Argo CD</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI14</strong> · Reconcile desired state, detect drift and rehearse reverting the declared version.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-44">Day 44 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Associate a commit and immutable image digest or local image ID with chart and configuration versions.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-45-block-2">Next action →</a></p>

<a id="day-45-block-2"></a>

**Block 2 · Terraform and security · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L451">CI15 · Infrastructure delivery</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L478">CI16 · Supply chain controls</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI15</strong> · Separate infrastructure planning and approval from application promotion.</li><li><strong>CI16</strong> · Use scoped short-lived identities, dependency checks, an SBOM and artifact verification.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-45-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Inspect a disposable image and its dependencies. Reduce the runtime image and run as an ordinary user.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-45-block-3">Next action →</a></p>

<a id="day-45-block-3"></a>

**Block 3 · Kubernetes delivery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/observability-learn/blob/901f3ee7764d0746d147f593fd46f3a5b9fff708/index.html#L720">OBS18 · Scale and cost</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>OBS18</strong> · Measure telemetry volume and test a retention, sampling or label change against diagnostic coverage.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-45-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Add a post-deployment validation Job that fails on incorrect IDs even when readiness succeeds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-46">Next action →</a></p>

<a id="day-46"></a>

**Thu · Day 46 · Can you reverse the change?**

<a id="day-46-block-1"></a>

**Block 1 · CI/CD · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L504">CI17 · Rollback and schema changes</a> · <a href="https://github.com/fefzoman/cicd-learn/blob/402d62bcdfca219a6770b100f23cc5eb45cfc2d8/index.html#L530">CI18 · Release incident</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>CI17</strong> · Plan compatible expansion, backfill, migration, rollback and later cleanup.</li><li><strong>CI18</strong> · Time recovery from a bad image or configuration. Verify data as well as readiness.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-45">Day 45 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a promotion workflow with a release manifest, explicit approval and recorded rollback target. Simulate approval locally if needed.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-46-block-2">Next action →</a></p>

<a id="day-46-block-2"></a>

**Block 2 · Terraform and security · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/terraform-learn/blob/026ef9c3525487376e365376116980384ea3e178/index.html#L547">TF18 · State recovery</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<ul><li><strong>TF18</strong> · Recover a disposable state copy and verify the next plan against known resource identities.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-46-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Rotate a synthetic configuration secret. Verify the updated workload, rollback behavior and absence of secret values in logs.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-46-block-3">Next action →</a></p>

<a id="day-46-block-3"></a>

**Block 3 · Kubernetes delivery · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-46-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Promote the identical tested artifact. Roll back the image and configuration together and run the validation Job again.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-47">Next action →</a></p>

<a id="day-47"></a>

**Fri · Day 47 · Integrated rehearsal**

<a id="day-47-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-46">Day 46 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Make each deployment traceable to an exact artifact.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-47-block-2">Next action →</a></p>

<a id="day-47-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-47-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use a single main branch, a release manifest and a release tag in a practice repository. Make one change eligible and leave another in dev. Build the selected release candidate, test it in staging, then promote those exact bytes to prod-sim.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-47-block-3">Next action →</a></p>

<a id="day-47-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-47-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-48">Next action →</a></p>

<a id="day-48"></a>

**Sat · Day 48 · Independent assessment**

<a id="day-48-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-47">Day 47 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A release decision containing candidate identity, promotion evidence and a rollback plan. <a href="#day-48-block-2">Next action →</a></p>

<a id="day-48-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-48-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Show the unrelated change is absent. Break validation once and prove delivery stops. Then recover a faulty release in 20 minutes and verify the restored output. Record which gates were simulated.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A release decision containing candidate identity, promotion evidence and a rollback plan. <a href="#day-48-block-3">Next action →</a></p>

<a id="day-48-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-08-lab">Week 08 starting section</a> · <a href="#week-08-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-48-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Keep workflow YAML, test receipts, manifest, image identity and rollback transcript. Explain why a tag pointing at the latest main commit could include unwanted work.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A release decision containing candidate identity, promotion evidence and a rollback plan. <a href="#week-08-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17 · linux systems deep dive</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html">K04 · deployments</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/helm-kustomize-operators/index.html">K13 · helm kustomize operators</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/supply-chain/index.html">K22 · supply chain</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/linux-and-pod-security/index.html">K20 · linux and pod security</a>

<a id="week-08-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Run the complete, corrupt and missing-evidence candidate decisions. Compare the previous, candidate and deployed content identifiers. Use K04 to repeat a rollout under traffic, and add an independent validation step before promoting a selected release.</p>

```bash
python3 homelabs/operations/lab.py release --candidate bad
python3 homelabs/operations/lab.py release --candidate good
python3 homelabs/operations/lab.py release --candidate unknown
```

### Evidence and interpretation

<p>The bad case aborts. The unknown case holds. Both retain the previous artifact and verify its bytes in the model. The good case selects the candidate. Both return simulated HTTP 200. These identifiers refer to local fixture bytes. In the real exercise capture the image digest separately. Record the exact rollback target and the data repair action.</p>

<a id="week-08-pass"></a>

### Assessment

Publish a practice release manifest with an explicit HOLD condition for insufficient data. Produce evidence that a bad candidate leaves the previous output intact, then demonstrate a clean rollback.

The next chapter looks at why even a correct release can amplify failures through concurrency and retries.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-09)

<a id="week-09"></a>

## 09 · Deadlines, backpressure and retries

**When does a second attempt turn a transient error into an outage?**

**This week’s result** · A tested Python observer with a bounded queue, cancellation and a retry policy.

<a id="week-09-theory"></a>

### How a slow dependency consumes a healthy service

<p><strong>Decision:</strong> Admit at most four active and eight waiting calls. With four blocked and eight waiting, offer 13 is refused, not “missing from the logs.” If the run deadline expires, classify each outstanding offer as timeout, expired, or cancelled, not bad content. Publish one terminal outcome per attempt and size the queue against remaining time rather than RAM alone.</p>

<p>Imagine the checker polls four destinations, one of which starts answering very slowly. Every scheduled poll creates another waiting task. Even if the CPU graph stays flat, those tasks occupy sockets, memory and worker slots. Once all slots are taken, a healthy destination waits behind the slow one. Its alarm now describes the observer’s queue. Add timestamps for enqueue, start and completion so that a long wait is distinguishable from a long call.</p>

<p>Backpressure means the receiving side signals that it cannot keep accepting work at the current rate. A bounded queue can refuse the next offer when full. If every blocked producer gets a new task instead, the backlog just moved. Bound the number of producers as well. Choose whether a producer should wait, reject a job or coalesce redundant samples. A missing observation must remain visible even if a later probe succeeds. Never coalesce two distinct financial effects just because the queue is full.</p>

#### Spend a single deadline

<p>A probe has two seconds from admission to verdict. Reserve 150 ms to validate and record a result. The queue has already used 300 ms. A retry has to fit the remaining budget including any backoff. Give the child operation the earlier of its local cap and the parent deadline minus the reserve.</p>

<table><thead><tr><th>Event</th><th>Time used</th><th>Time remaining for calls</th></tr></thead><tbody>
<tr><td>Admission after queue</td><td>300 ms</td><td>1,550 ms</td></tr>
<tr><td>First attempt times out</td><td>800 ms</td><td>750 ms</td></tr>
<tr><td>Jittered wait</td><td>180 ms</td><td>570 ms</td></tr>
<tr><td>Proposed second attempt needs at least 600 ms</td><td>0 ms</td><td>570 ms, stop here</td></tr>
</tbody></table>

<p>Resetting a two-second timeout on every call would allow a locally compliant client to miss the end-to-end deadline. Pass the parent context into queue admission, the transport and result delivery. A worker trying to send a verdict after a collector has exited also needs a cancellation path. Have a single coordinator close the results channel after all writers finish. Test cancellation with a full queue and a slow handler, then prove a second clean run can finish.</p>

#### Set a retry budget

<p>If three layers each allow one initial call and two retries, a single original operation can reach the database 27 times. A retry storm consumes exactly the capacity needed for recovery. Assign one layer ownership. For a practice limit of ten extra calls per hundred initial calls, 500 initial calls fund at most 50 retries. Count actual attempts and exhausted budgets separately. Cap exponential delays and randomize each wait to prevent clients waking together. Randomness spreads demand. It cannot create capacity.</p>

### Apply the limits to the Python observer

<p>If an observer waits indefinitely on a dependency, a single unhealthy source can silence every subsequent check. Give each logical operation a total deadline and bound the number of concurrent operations. Cancellation is part of normal control flow. A timed-out observer must release its connections and avoid reporting a successful check.</p>

#### Account for waiting work

<p>Little’s law relates average work in the system, arrival rate and average time in a stable system. At 40 requests per second and 250 ms average duration, about 10 requests are in flight on average. At 2 seconds, the same offered rate would require about 80. A 20-worker limit prevents unbounded simultaneous work but a queue still needs a ceiling, a deadline and an overload policy. The average is not a safe maximum during bursts.</p>

<p>The sample Python observer limits the body size and gives the whole run a two-second monotonic deadline. It rejects redirects and inspects exact lines. Its per-call timeout is shorter than the run deadline. To investigate, preserve the stage and elapsed time in logs. Add low-cardinality labels to metrics. Keep the interval ID in the trace.</p>

#### Pick the right abstraction

<p>A request that succeeds after the caller’s deadline may still have caused an effect. Canceling an HTTP request cannot prove the server rolled back a write. Combine cancellation with idempotency and an explicit status check before retrying a side-effecting request.</p>

#### Check your reasoning

<p>With four workers and a queue of eight, a thirteenth check arrives while all slots are occupied. What will the operator see?</p>

<details class="solution"><summary>Compare your answer</summary><p>That depends on admission policy. An immediate refusal should increment an explicit rejected or unobserved count. A blocked sender spends its original deadline. In neither case can you infer that the remote service failed. Test the distinction with a healthy destination behind a deliberately slow one.</p></details>

[Further reading](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Build a bounded release check**

Use the release gate from week 8 as a client of your observer. Submit thirteen checks to four busy workers and an eight-place queue. Record admissions, rejections, cancellations and completed results. Make the input list and the terminal verdicts reconcile. Document which verdicts should hold a release when the observer itself is impaired.

<a id="day-49"></a>

**Mon · Day 49 · Who owns the work?**

<a id="day-49-block-1"></a>

**Block 1 · Python · 2 h**

<p><strong>Start:</strong> <a href="#week-09-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L97">DS01 · System models and partial failure</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L124">DS02 · Time and ordering</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>DS01</strong> · Draw API, queue, worker, store and verifier boundaries. Identify ambiguous outcomes.</li><li><strong>DS02</strong> · Separate wall time, monotonic duration, causal ordering and logical clocks.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-48">Day 48 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Read the observer’s attempt and evidence functions. Run the baseline and label every attempt with a delivery key, distinct attempt ID, observed UTC time and monotonic latency.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-49-block-2">Next action →</a></p>

<a id="day-49-block-2"></a>

**Block 2 · Concurrency · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L52">PERF01 · Experimental method</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L87">PERF02 · Latency, throughput and utilization</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF01</strong> · Fix the input mix, environment, warm-up and repetition count. State a falsifiable hypothesis.</li><li><strong>PERF02</strong> · Record offered, admitted, rejected and uniquely completed operations separately.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-49-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Start a small fixed worker pool with asyncio tasks and a bounded queue. Assign ownership of cancellation and shutdown.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-49-block-3">Next action →</a></p>

<a id="day-49-block-3"></a>

**Block 3 · Instrumentation · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L105">PERF03 · Latency distributions</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF03</strong> · Calculate p50, p95 and p99 from samples. Compare tails and distinguish success from fast failures.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-49-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Emit structured JSON logs and Prometheus counters. Keep identifiers in logs only.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-50">Next action →</a></p>

<a id="day-50"></a>

**Tue · Day 50 · How much work fits?**

<a id="day-50-block-1"></a>

**Block 1 · Python · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L145">DS03 · Network uncertainty</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>DS03</strong> · Compare delayed, dropped and refused requests. Explain the limits of timeout-based failure detection.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-49">Day 49 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Parse a manifest, accept a batch URL and check HTTP status and exact ID membership. Compare with C fixtures.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-50-block-2">Next action →</a></p>

<a id="day-50-block-2"></a>

**Block 2 · Concurrency · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L170">DS04 · Consistency</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L192">DS05 · CAP and PACELC</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L214">DS06 · Replication</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>DS04</strong> · Test stale reads, read-your-writes and monotonic reads against a delayed replica model.</li><li><strong>DS05</strong> · Defend a choice during a partition and a separate latency trade-off in normal operation.</li><li><strong>DS06</strong> · Compare synchronous and asynchronous acknowledgement and measure lag after a write.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-50-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Hold four workers at the barrier, enqueue eight checks and offer one more. Record all 13 terminal outcomes and show no fifth active check.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-50-block-3">Next action →</a></p>

<a id="day-50-block-3"></a>

**Block 3 · Instrumentation · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L123">PERF04 · Queueing and Little’s law</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF04</strong> · Estimate mean concurrency under stable load. Predict backlog growth when arrivals exceed capacity.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-50-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Add a trace span per fetch and check. Mark timeout, bad status and invalid content separately.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-51">Next action →</a></p>

<a id="day-51"></a>

**Wed · Day 51 · What happens on timeout?**

<a id="day-51-block-1"></a>

**Block 1 · Python · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L456">DS16 · Timeouts and retries</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>DS16</strong> · Propagate a total deadline, cap attempts and randomize backoff. Classify permanent errors.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-50">Day 50 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare the per-call budget with the run deadline. Send a delayed response and a trickling response; verify both cannot count as successful after the deadline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-51-block-2">Next action →</a></p>

<a id="day-51-block-2"></a>

**Block 2 · Concurrency · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L142">PERF05 · CPU scheduling</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L163">PERF06 · Memory pressure</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF05</strong> · Separate execution time, run-queue delay, contention and throttling.</li><li><strong>PERF06</strong> · Distinguish virtual size, RSS, page faults, reclaim and cgroup memory pressure.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-51-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Cancel a batch with active and queued attempts. Compare cancelled with refused outcomes; inject a worker failure and prove the remaining queue can still drain.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-51-block-3">Next action →</a></p>

<a id="day-51-block-3"></a>

**Block 3 · Instrumentation · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-51-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build for the Minikube node architecture. Run the same fixtures as a Job under a non-root identity.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-52">Next action →</a></p>

<a id="day-52"></a>

**Thu · Day 52 · Does the probe terminate cleanly?**

<a id="day-52-block-1"></a>

**Block 1 · Python · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L248">PERF10 · Profiling and flame graphs</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L292">PERF12 · Python application profiling</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF10</strong> · Compare syscall traces and CPU samples. Identify work that waits off CPU.</li><li><strong>PERF12</strong> · Use cProfile and tracemalloc on a bounded worker. Compare with the C checker baseline.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-51">Day 51 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the loopback and shared-byte tests. Add one new case that teases apart HTTP health, body correctness and delivery freshness.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-52-block-2">Next action →</a></p>

<a id="day-52-block-2"></a>

**Block 2 · Concurrency · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-52-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare sequential and bounded concurrent runs. Inspect latency and maximum concurrency under a slow dependency.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-52-block-3">Next action →</a></p>

<a id="day-52-block-3"></a>

**Block 3 · Instrumentation · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-52-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Integrate Python tests into the release workflow. Reuse last week’s validation gate.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-53">Next action →</a></p>

<a id="day-53"></a>

**Fri · Day 53 · Integrated rehearsal**

<a id="day-53-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-52">Day 52 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Replace repeated manual checks with a cancellable client.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-53-block-2">Next action →</a></p>

<a id="day-53-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-53-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the C checker and Python client against the same fixture set. Add a server that delays a response beyond the configured deadline. Interrupt a concurrent run and check for work left behind.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-53-block-3">Next action →</a></p>

<a id="day-53-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-53-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-54">Next action →</a></p>

<a id="day-54"></a>

**Sat · Day 54 · Independent assessment**

<a id="day-54-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-53">Day 53 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested Python observer with a bounded queue, cancellation and a retry policy. <a href="#day-54-block-2">Next action →</a></p>

<a id="day-54-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-54-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Demonstrate C/Python content parity, then independently reconcile 13 offered attempts and prove expiry and cancellation leave no worker tasks behind.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested Python observer with a bounded queue, cancellation and a retry policy. <a href="#day-54-block-3">Next action →</a></p>

<a id="day-54-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-09-lab">Week 09 starting section</a> · <a href="#week-09-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-54-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Publish a local README, test matrix, trace and CI result. Explain where Python handles a failure differently from the shell wrapper.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested Python observer with a bounded queue, cancellation and a retry policy. <a href="#week-09-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html">L16 · linux ipc sockets and terminals</a> · <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html">C28 · systems boundaries</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html">K09 · service discovery</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17 · pipeline recovery</a>

<a id="week-09-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Run the loopback server in terminal A and the Python observer in terminal B. Compare HTTP health, exact content, and freshness separately. The HTTP controls serve January 2026 data, so a live observation now is late; the versioned fixture supplies synthetic timestamps for time-boundary tests.</p>

```bash
python3 homelabs/operations/lab.py serve
# Terminal B, from sre-learn:
python3 homelabs/operations/observer.py good
python3 homelabs/operations/observer.py duplicate
python3 homelabs/operations/observer.py missing
make observer-test
# Stop terminal A with Ctrl-C.
```

<p>For admission accounting hold four started calls behind the test barrier, fill eight waiting slots, then offer a thirteenth. Save one result per offer and distinguish refused from expired, cancelled and failed. No refusal becomes a success after a retry. Extend the test with a different arrival order rather than raising the limits.</p>

<a id="week-09-pass"></a>

### Assessment

Show a maximum of four active checks under saturation, an explicit verdict for every scheduled check and prompt shutdown with queued work. State which failures are eligible for retry and who owns that decision.

A deadline can stop waiting without undoing a write. Next, recover when the effect of an attempt is unknown.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-10)

<a id="week-10"></a>

## 10 · Durable effects and verified restoration

**How can a system safely repeat work after losing an acknowledgement?**

**This week’s result** · A crash matrix and a timed restore reconciled against an independent manifest.

<a id="week-10-theory"></a>

### The gap between a durable write and a durable receipt

<p><strong>Decision:</strong> A crash after commit but before receipt leaves a committed effect. When ten keys total 55, three identical retries leave 55; a conflicting retry for key 10 cannot overwrite it. Restore to an independent target and compare all key/value pairs, not the sum: swapping the values of keys 1 and 2 keeps the total unchanged. A cancellation signal is not proof the transaction rolled back.</p>

<p>Suppose a consumer reads a payment event for 90 units, writes a credit and acknowledges the message. A network failure hides the acknowledgement. The producer cannot infer whether the credit exists. Repeating an increment can pay twice. Silently discarding the message can lose the credit. Give each business operation a stable identity that both sides can query after a restart. An attempt identifier is useful for tracing, but it changes on redelivery.</p>

<table><thead><tr><th>Stop the worker here</th><th>What survives</th><th>What the replacement must do</th></tr></thead><tbody>
<tr><td>After read, before transaction</td><td>No committed effect</td><td>Process using the original key</td></tr>
<tr><td>After insert, before commit</td><td>No durable result from this transaction</td><td>Wait for resolution, then retry safely</td></tr>
<tr><td>After commit, before acknowledgement</td><td>Effect and completion row</td><td>Read and compare, return the prior result</td></tr>
<tr><td>After acknowledgement</td><td>Completed work</td><td>Retain the identity through the possible replay horizon</td></tr>
</tbody></table>

#### Decide what the key means

<p>A useful key might include producer, account, interval and source event ID. The same event ID on two producers may describe different events. Hash the canonical business fields or compare their values to detect a collision or a correction. Include the schema version when it changes interpretation. A matching key with an amended amount demands a correction workflow and an audit trail. An unconditional “ignore on conflict” silently hides it.</p>

<p>Two workers can both observe absence before either writes. Enforce uniqueness where the effect is committed. If a concurrent transaction wins, read its committed value under the database’s isolation rules and compare it to the proposed value. Exercise this with two sessions. A sequential replay only tests one ordering. If a downstream effect is performed outside the transaction, draw the second acknowledgement boundary and repeat the crash analysis there.</p>

#### Measure the recovery gap

<p>Suppose corruption is detected at 09:24. The last verified snapshot is from 09:00 and an independent log covers every event through 09:20. If later input is unrecoverable, the recoverable point is four minutes behind detection assuming detection coincides with failure. A snapshot age of 24 minutes alone would overstate the gap. Record the actual time of disruption separately if corruption began earlier. Measure how far back you must rewind and how much data remains permanently missing as distinct quantities.</p>

<p>Start a recovery timer at disruption. Mount a separate target, verify the snapshot, restore it, replay validated events in key order where ordering matters, reconcile with the producer and inspect the result as a reader. Include cutover in the timer. Reopening the database early can release partially repaired totals. Keep the reader on a labeled last-known-good result until the checks pass.</p>

### Enforce identity across process failures

<p>A worker commits a row, then crashes before acknowledging the queue message. The replacement receives the work again. Acknowledging first risks silent loss if the database write fails. Committing first can cause redelivery. Put the business effect and its completion record inside one transaction and make the logical key unique. A receiver must distinguish identical replay from changed content.</p>

#### What is actually atomic?

<p>The transaction can cover rows in a single database. A separate broker, webhook or e-mail provider lies outside that boundary. A transactional outbox records the intent durably alongside the result. A dispatcher can still send twice after a lost acknowledgement. Make the receiving operation idempotent or reconcile duplicates explicitly.</p>

<p>A lease prevents healthy workers from claiming the same item at once. If a paused worker resumes after its lease expires, a newer worker may already own it. Compare a fencing token or current version in the write transaction to reject stale owners. A timer by itself cannot enforce exclusive writes.</p>

#### Restore against an independent truth

<p>The lab snapshots eight committed records, adds two more and retries three. Restoring the file into a clean database should initially leave two gaps. Obtain the missing keys from an independent manifest, replay just those keys and reconcile both amounts and identities. Matching totals can conceal one missing record offset by another duplicate.</p>

#### Check your reasoning

<p>The restored table has ten rows and sums to 55. Can you authorize publication?</p>

<details class="solution"><summary>Compare your answer</summary><p>No. Replace 90 and 100 with 80 and 110 and both aggregate tests still pass. Compare expected and actual keys in both directions, check multiplicity, compare each value and validate the interval. Then verify what the consumer can read.</p></details>

[Further reading](https://sre.google/sre-book/data-integrity/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Measure the effect of a lost response**

Force the uncertainty from week 9 at the commit boundary. In the lab, compare the keys before restore, immediately after restore and after replay. Reconcile values, repeat the replay and compare elapsed time with your week 7 target. Decide how much recovery capacity is needed to catch up while new batches arrive.

<a id="day-55"></a>

**Mon · Day 55 · Which key identifies an effect?**

<a id="day-55-block-1"></a>

**Block 1 · Distributed systems · 2 h**

<p><strong>Start:</strong> <a href="#week-10-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L310">DS10 · Locks, leases and fencing</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS10</strong> · Pause a worker across lease expiry and reject its stale write with a version check.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-54">Day 54 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Draw delivery, acknowledgement and commit boundaries. Choose at-least-once delivery and define a stable idempotency key.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-55-block-2">Next action →</a></p>

<a id="day-55-block-2"></a>

**Block 2 · PostgreSQL and recovery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L333">DS11 · Transactions and isolation</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS11</strong> · Reproduce an anomaly in two PostgreSQL sessions. Compare isolation, locking and retry choices.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-55-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run a disposable PostgreSQL instance. Create a batch ledger with a unique business key and a transaction around the result.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-55-block-3">Next action →</a></p>

<a id="day-55-block-3"></a>

**Block 3 · Python worker · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-55-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Add a durable work table. Claim work with an expiring lease or transactional claim. Define recovery for abandoned work.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-56">Next action →</a></p>

<a id="day-56"></a>

**Tue · Day 56 · What if the receipt is lost?**

<a id="day-56-block-1"></a>

**Block 1 · Distributed systems · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L379">DS13 · Message delivery</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS13</strong> · Compare acknowledgement before and after commit. Trace Kafka offsets and consumer redelivery.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-55">Day 55 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Model retries with capped exponential backoff and jitter. Separate transient errors from invalid content.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-56-block-2">Next action →</a></p>

<a id="day-56-block-2"></a>

**Block 2 · PostgreSQL and recovery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L206">PERF08 · Storage and filesystem I/O</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF08</strong> · Compare synchronous writes, caching and queueing using bounded disposable test files.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-56-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare a lock wait with a saturated connection pool. Inspect pg_stat_activity and blocking sessions.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-56-block-3">Next action →</a></p>

<a id="day-56-block-3"></a>

**Block 3 · Python worker · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L400">DS14 · Idempotency</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L436">DS15 · Outbox and CDC</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS14</strong> · Enforce a stable business key. Return identical results on retries and surface payload conflicts.</li><li><strong>DS15</strong> · Commit state and publication intent together. Test redelivery at the downstream consumer.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-56-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Commit the result before acknowledging the item. Add a controlled stop between those actions.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-57">Next action →</a></p>

<a id="day-57"></a>

**Wed · Day 57 · Can a backup restore the truth?**

<a id="day-57-block-1"></a>

**Block 1 · Distributed systems · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L574">DS20 · Integrity and replay</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS20</strong> · Reconcile source keys, multiplicities and amounts. Repair missing intervals without erasing historical misses.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-56">Day 56 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Explore read-after-write behavior and stale reads using a delayed synthetic replica. Distinguish simulation from replication.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-57-block-2">Next action →</a></p>

<a id="day-57-block-2"></a>

**Block 2 · PostgreSQL and recovery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L600">DS21 · Backup and restoration</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L312">PERF13 · Database performance</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>DS21</strong> · Restore a clean target, replay retained inputs and measure verified recovery time and lost data.</li><li><strong>PERF13</strong> · Read query plans and distinguish slow SQL, lock waits, connection pressure and storage latency.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-57-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Back up the lab database. Restore it into a clean instance and compare the ledger against expected inputs.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-57-block-3">Next action →</a></p>

<a id="day-57-block-3"></a>

**Block 3 · Python worker · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L229">PERF09 · Network performance</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF09</strong> · Measure throughput and latency separately. Correlate connection delay with application timing.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-57-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Restart and redeliver the same item. Reject a conflicting payload with the same key.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-58">Next action →</a></p>

<a id="day-58"></a>

**Thu · Day 58 · How do you catch up safely?**

<a id="day-58-block-1"></a>

**Block 1 · Distributed systems · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-57">Day 57 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Introduce a bounded queue, overload policy and dead-letter path. Explain when replay is safe.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-58-block-2">Next action →</a></p>

<a id="day-58-block-2"></a>

**Block 2 · PostgreSQL and recovery · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L355">PERF15 · Bottleneck isolation</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF15</strong> · Change one limit, hold the workload constant and test a competing explanation.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-58-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Simulate missing post-backup rows. Replay from retained fixtures and measure recovery time and data loss before and after replay.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-58-block-3">Next action →</a></p>

<a id="day-58-block-3"></a>

**Block 3 · Python worker · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-58-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Bound retry attempts and in-flight calls. Route persistent invalid inputs to a failed-work table.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-59">Next action →</a></p>

<a id="day-59"></a>

**Fri · Day 59 · Integrated rehearsal**

<a id="day-59-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-58">Day 58 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Protect the result when the worker crashes after writing it.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-59-block-2">Next action →</a></p>

<a id="day-59-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-59-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Use the same service and 100 synthetic batches. Stop the worker after commit but before acknowledgement. Deliver the item twice. Restore a backup separately and replay missing work. Compare with how Kafka offsets and Celery acknowledgements behave.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-59-block-3">Next action →</a></p>

<a id="day-59-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-59-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-60">Next action →</a></p>

<a id="day-60"></a>

**Sat · Day 60 · Independent assessment**

<a id="day-60-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-59">Day 59 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A crash matrix and a timed restore reconciled against an independent manifest. <a href="#day-60-block-2">Next action →</a></p>

<a id="day-60-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-60-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Show exactly one durable result per valid key and explicit failure for conflicting content. Quantify recovery time and missing rows with evidence. Name any external side effect your transaction cannot protect.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A crash matrix and a timed restore reconciled against an independent manifest. <a href="#day-60-block-3">Next action →</a></p>

<a id="day-60-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-10-lab">Week 10 starting section</a> · <a href="#week-10-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-60-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Keep schema, fault timeline, duplicate test, restore log and replay checklist. Explain how a stale lease can lead to simultaneous processing.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A crash matrix and a timed restore reconciled against an independent manifest. <a href="#week-10-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/23-storage-and-file-service-operations.html">L23 · storage and file service operations</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05 · batch and node workloads</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12 · persistent storage</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17 · pipeline recovery</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kubernetes · Pipeline reference</a>

<a id="week-10-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Run the local SQLite experiment. Inspect the transaction and snapshot in lab.py. Move the backup earlier by one record in a scratch branch. Predict the missing IDs before execution. Repeat the scenario against the K17 PostgreSQL design when ready.</p>

```bash
python3 homelabs/operations/lab.py replay
python3 -m unittest discover -s tests -v
```

### Evidence and interpretation

<p>Expect three replays, one conflict, missing IDs 9 and 10 before repair, ten restored results and a total of 55. A real SQLite subprocess exits after commit but before acknowledgement; redelivery and clean-target restore are exercised locally. It does not establish PostgreSQL lock semantics, broker durability or safety under concurrent claims.</p>

### Live extension · PostgreSQL reconciliation

<p>Run the following in a disposable local database with psql configured for that database. Review the connection before starting. The script creates only temporary tables in one session and rolls back.</p>

```bash
psql -X -c '\conninfo'
psql -X -v ON_ERROR_STOP=1 -f homelabs/operations/ledger.sql
```

<p>Expect missing keys 9 and 10, one changed amount for key 10, and ten rows totaling 55. In a working copy add one incorrect value just before the final assertion. Predict why the assertion fails even if the row count remains ten. This SQL exercise checks reconciliation. For an actual restore test, restore a dump of a throwaway database into a separately named empty database and compare the restored keys against the independently saved manifest. Record begin time, first readable result and first verified complete result. Never point a lab restore at the source.</p>

#### Transfer to the running pipeline

<p>Open <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kubernetes · Pipeline reference</a> and follow its reference recovery drill in a dedicated profile. Use the reference’s own ten amounts and retry three IDs. The reference needs Kubernetes 1.32+ and CSI storage. Both use amounts 1 through 10, totaling 55. Restart the worker and verify both an identical retry and a conflicting value. Track elapsed time through the consumer read.</p>

<a id="week-10-pass"></a>

### Assessment

Predict the gaps and conflicts, restore to an isolated target, reconcile every amount, and demonstrate a repeated replay with zero added effects. Compare measured time and remaining loss to week 7.

Recovery usually shares finite capacity with current traffic. Next, decide what to admit while repairing a backlog.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-11)

<a id="week-11"></a>

## 11 · Overload, toil and operating policy

**Which work should you protect when the service cannot keep every promise?**

**This week’s result** · A tested admission rule and a decision on whether normal releases can resume.

<a id="week-11-theory"></a>

### A healthy average can conceal an impossible deadline

<p><strong>Decision:</strong> Reserve current capacity before draining replay. A backlog of 1,200 with offered 40/s and useful service 50/s takes 1,200/(50−40) = 120 seconds under steady rates. At 40/s it never drains; at 35/s it grows. If a measured run takes 180 seconds, inspect warm-up, retries and service time by outcome before buying replicas. Do not release when surviving capacity cannot clear work before the user deadline.</p>

<p>Imagine ten-minute reports waiting behind historical replays. Both queues compete for one database pool. The replay team optimizes rows per second with large transactions. The dashboard team optimizes the age of the oldest unpublished interval. Throughput can rise at the same time that freshness gets worse. Separate traffic classes and record unique completed items, queue age and deadline misses by class.</p>

#### Build a load experiment that can fail

<p>Start with one fixed input mix and a warmed-up dependency. Send a fixed number of arrivals each second, independent of how quickly earlier requests finish. A generator that waits for each response before sending more automatically eases pressure as the service slows. That can hide queue growth. Record intended arrival times, actual dispatch times and refusals so that an overloaded generator is visible.</p>

<table><thead><tr><th>Illustrative stage</th><th>Offered per second</th><th>Useful completions per second</th><th>Observation</th></tr></thead><tbody>
<tr><td>Warm baseline</td><td>25</td><td>25</td><td>Queue remains empty</td></tr>
<tr><td>Near saturation</td><td>45</td><td>45</td><td>Tail latency grows, queue drains after bursts</td></tr>
<tr><td>Overload for 60 seconds</td><td>65</td><td>50</td><td>900 items accumulate if nothing is dropped</td></tr>
<tr><td>Recovery at lower demand</td><td>35</td><td>50</td><td>The accumulated work takes another 60 seconds</td></tr>
</tbody></table>

<p>Plot the oldest pending age against the deadline. The numerical model assumes homogeneous items, constant capacity and no retry traffic. If the experiment takes twice as long, measure new arrivals during recovery, startup delay and time waiting on locks. Change one variable and rerun. Report where the model fails before drawing a scaling recommendation.</p>

#### Reserve capacity with an explicit tradeoff

<p>Suppose useful service is 50 items per second and current traffic needs 40. Reserving 42 for current work guarantees two units of margin under this model. Historical repair can count on eight when the reservation is fully used. A work-conserving scheduler can lend idle slots to repair as long as the next current item can reclaim them quickly. With long uninterruptible transactions, lending can break the guarantee. Test how long the most expensive replay holds a connection.</p>

#### Use operating data to change the design

<p>A page followed by the same manual pause five times a week is a candidate for toil reduction. At 18 minutes per action the team spends 90 minutes weekly. A six-hour automation project breaks even after four weeks if it removes all those actions and has no maintenance cost. Include false positives, ongoing maintenance and the cost of an incorrect automatic pause. Start in observation mode. Compare proposed pauses with operator decisions and define an escape hatch.</p>

<p>Write a change policy before running out of budget. Specify a review window, the owner who can approve an exception, the smallest permitted mitigation and the evidence needed to resume normal releases. A reliability fix can still be risky. Limit its exposure and demand the same rollback evidence you collected in week 8.</p>

### Connect admission to the monthly target

<p>A backlog is an amount of unfinished work. Recovery requires useful completion rate above arrival rate. For 1,200 queued items, 40 new items per second and 50 useful completions per second, the spare rate is 10 and the ideal drain time is 120 seconds. At 40 completions per second the backlog never shrinks. Count unique successful outputs rather than retry attempts.</p>

#### Add the cost of delay

<p>If the service initially completes 30 per second for a 60-second scale-out delay, 600 more items accumulate. At 50 per second afterward it takes another 180 seconds to clear 1,800 items. Total recovery is 240 seconds. Doubling worker count cannot rescue a saturated database if connections are the limiting resource. Reduce in-flight demand or isolate an overloaded dependency before adding replicas.</p>

#### Choose an overload policy

<p>Reject work early when the caller can retry safely and bounded admission is necessary. Queue it only when waiting still fits its deadline. Reserve capacity for recovery and avoid synchronized retries through capped backoff with jitter. Three layers each making three total attempts can issue 27 leaf calls for a single request. Place retry ownership at a deliberate boundary.</p>

#### Relate performance to risk

<p>A single monthly objective can conceal a concentrated outage. Compare a long window with a short window to ask both whether the service has spent material budget and whether the failure continues. Separate a page requiring immediate action from a ticket for longer-term capacity. When a 99.5% objective over 4,320 windows has 21 failures, there is no room for another whole failure. The next miss crosses the threshold.</p>

#### Check your reasoning

<p>The queue is shrinking, but the oldest item is getting older. Is it safe to close the incident?</p>

<details class="solution"><summary>Compare your answer</summary><p>Inspect age by class and follow the oldest key. A stuck item can starve while thousands of newer ones finish. Verify whether it is already past deadline, whether a consumer is blocked and whether quarantine or replay is safe. Aggregate drain alone cannot prove recovery.</p></details>

[Further reading](https://sre.google/sre-book/handling-overload/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Choose an operating policy**

Use the measured replay throughput from week 10. Subtract current demand and predict whether the backlog drains. Compare with the fixed model in the lab. Write a policy for normal releases and reliability repairs at 21 and 22 misses. Give the operator a precise trigger for stopping replay if new deliveries start to slip.

<a id="day-61"></a>

**Mon · Day 61 · What is useful throughput?**

<a id="day-61-block-1"></a>

**Block 1 · Performance · 2 h**

<p><strong>Start:</strong> <a href="#week-11-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L336">PERF14 · Load testing</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF14</strong> · Design load, stress, spike and soak tests. Detect coordinated omission and generator saturation.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-60">Day 60 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Generate controlled traffic with a fixed seed. Record arrival rate, completion rate, queue depth, CPU and latency percentiles.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-61-block-2">Next action →</a></p>

<a id="day-61-block-2"></a>

**Block 2 · SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L496">DS17 · Backpressure</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>DS17</strong> · Bound a queue and worker pool. Measure refusal, queue age and cancellation under saturation.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-61-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Define a 99.5% objective over 30 days for ten-minute windows. Write explicit rules for corrections, maintenance and no data.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-61-block-3">Next action →</a></p>

<a id="day-61-block-3"></a>

**Block 3 · Reliability design · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-61-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Add timeout budgets and bounded retries to the diagram. Identify where failures multiply across layers.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-62">Next action →</a></p>

<a id="day-62"></a>

**Tue · Day 62 · Which resource saturates first?**

<a id="day-62-block-1"></a>

**Block 1 · Performance · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L373">PERF16 · Kubernetes resource controls</a> · <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L398">PERF17 · Autoscaling</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF16</strong> · Compare CPU requests, limits, placement failure, throttling and memory termination.</li><li><strong>PERF17</strong> · Measure detection, startup, readiness, cooldown and pressure on shared dependencies.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-61">Day 61 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Find the first saturated component by changing only one limit per experiment.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-62-block-2">Next action →</a></p>

<a id="day-62-block-2"></a>

**Block 2 · SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L521">DS18 · Circuit breakers and bulkheads</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>DS18</strong> · Isolate dependency pools and compare closed, open and half-open recovery.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-62-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Calculate the error budget from the scheduled windows. Compare elapsed downtime with discrete failed windows.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-62-block-3">Next action →</a></p>

<a id="day-62-block-3"></a>

**Block 3 · Reliability design · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-62-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare load shedding, concurrency limits and scale-out against the same workload.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-63">Next action →</a></p>

<a id="day-63"></a>

**Wed · Day 63 · Will the backlog drain?**

<a id="day-63-block-1"></a>

**Block 1 · Performance · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L424">PERF18 · Capacity planning</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF18</strong> · Estimate sustainable demand, headroom after node loss and backlog drain time.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-62">Day 62 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Estimate drain time as backlog divided by spare throughput. Test the prediction with a second run.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-63-block-2">Next action →</a></p>

<a id="day-63-block-2"></a>

**Block 2 · SRE · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L544">DS19 · Cascading failures</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>DS19</strong> · Quantify retry amplification and prevent a slow dependency from exhausting healthy capacity.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-63-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Replay a synthetic 30-day ledger. Test both a fast spike and a slow persistent failure with sample counts visible.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-63-block-3">Next action →</a></p>

<a id="day-63-block-3"></a>

**Block 3 · Reliability design · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-63-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Model failure of a dependency and delayed recovery. Define an escalation point and a safe degraded mode.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-64">Next action →</a></p>

<a id="day-64"></a>

**Thu · Day 64 · Is there room to release?**

<a id="day-64-block-1"></a>

**Block 1 · Performance · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L446">PERF19 · Admission control</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF19</strong> · Compare load shedding, concurrency caps and reserved capacity for current deliveries during replay.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-63">Day 63 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Compare fixed replicas and HPA. Measure startup delay and downstream connection pressure.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-64-block-2">Next action →</a></p>

<a id="day-64-block-2"></a>

**Block 2 · SRE · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-64-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a release policy and two actionable alerts. Use direct missed-deadline alerts where sparse data makes short ratios unstable.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-64-block-3">Next action →</a></p>

<a id="day-64-block-3"></a>

**Block 3 · Reliability design · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-64-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a short design review covering cost, capacity, recovery objectives and the remaining single points of failure.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-65">Next action →</a></p>

<a id="day-65"></a>

**Fri · Day 65 · Integrated rehearsal**

<a id="day-65-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-64">Day 64 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Translate saturation and late batches into an operating decision.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-65-block-2">Next action →</a></p>

<a id="day-65-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-65-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Build a backlog of 1,200 items with an arrival rate of 40/s and service rate of 50/s as an initial model. Predict the drain time, then measure actual rates under controlled load. Replay the 30-day ledger separately.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-65-block-3">Next action →</a></p>

<a id="day-65-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-65-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-66">Next action →</a></p>

<a id="day-66"></a>

**Sat · Day 66 · Independent assessment**

<a id="day-66-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-65">Day 65 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Close gaps from Friday. Recreate the lab from saved inputs and check that the original baseline still holds.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested admission rule and a decision on whether normal releases can resume. <a href="#day-66-block-2">Next action →</a></p>

<a id="day-66-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-66-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Explain the ideal 120-second drain and why recovery stalls when arrivals meet or exceed capacity. For 4,320 windows, prove that 21 bad windows pass the objective and 22 fail. Defend a release decision.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested admission rule and a decision on whether normal releases can resume. <a href="#day-66-block-3">Next action →</a></p>

<a id="day-66-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-11-lab">Week 11 starting section</a> · <a href="#week-11-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-66-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Save load scripts, measured rates, prediction error, SLO calculations, alert tests and release recommendation.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. A tested admission rule and a decision on whether normal releases can resume. <a href="#week-11-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/19-benchmarking-and-capacity.html">L19 · benchmarking and capacity</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20 · resource and cloud performance</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07 · capacity and autoscaling</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17 · pipeline recovery</a>

<a id="week-11-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Calculate the answers by hand. Compare the two results and change service to 45. Use K07 B to measure a real scale-out and cooldown, then replace the model’s rates with the observed numbers in a separate worksheet.</p>

```bash
python3 homelabs/operations/lab.py capacity --service 50 --bad 21
python3 homelabs/operations/lab.py capacity --service 40 --bad 22
python3 homelabs/operations/lab.py capacity --service 45 --bad 21
```

### Evidence and interpretation

<p>Expect 120 seconds, no finite drain time and 240 seconds respectively. Compare these steady-state predictions with the tick simulation (130, no drain within 300 ticks, 250). The model reserves up to 40 slots for current work and adds ten seconds of startup before replay starts; at 35/s it explicitly refuses five current items per tick. A tick is a simulated second, not a wall-clock measurement. The 22-failure case breaches the SLO. Write the release decision, one exception for a reliability fix and a measurable condition for resuming normal changes.</p>

<a id="week-11-pass"></a>

### Assessment

Measure arrival and useful service rates, predict recovery time and explain the observed difference. Demonstrate a class reservation or admission cap and defend a release decision at both 21 and 22 misses.

Your policy sets priorities in advance. The final drill tests whether you can apply them with incomplete evidence.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#week-12)

<a id="week-12"></a>

## 12 · Incident command and blameless review

**What can you safely change and communicate before you know the cause?**

**This week’s result** · An incident record with independent recovery evidence and two tested preventive changes.

<a id="week-12-theory"></a>

### Run the response as a series of decisions

<p><strong>Decision:</strong> Keep the freeze until a restored independent reader verifies two new windows. Put producer, consumer and responder events on one UTC timeline, marking clock uncertainty and disagreements. The lead decides, the operator executes, and the scribe records exact times and the next public update. A review item must name an owner, a deadline and a failing-then-passing test, not “be more careful.”</p>

<p>During an incident the scarce resource is often shared attention. Three people restarting different components simultaneously can remove the only evidence that distinguished their hypotheses. Maintain a single live record. For every change write the current symptom, intended effect, owner, time limit and undo condition. Announce who can authorize a second change if the first one fails. In a solo exercise write the decision before switching from lead to operator.</p>

#### Worked rehearsal · a delayed inventory report

<p>Use a separate afternoon scenario to practice before the assessed morning case. A buyer must decide by 14:10. The reader still shows 13:50 data. The latest worker claims success. The shadow reader sees a current object at a different path. A publication configuration changed at 14:03. The configuration is a plausible explanation. It is still possible that the reader cached a valid old response.</p>

<table><thead><tr><th>UTC</th><th>Evidence or action</th><th>Decision</th></tr></thead><tbody>
<tr><td>14:10</td><td>Deadline missed for the 14:00 batch</td><td>Declare impact and mark the displayed data stale</td></tr>
<tr><td>14:12</td><td>The independent reader alerts</td><td>Assign lead, operator and communications</td></tr>
<tr><td>14:14</td><td>A direct read of the configured origin also returns old data</td><td>A browser cache alone cannot explain the symptom</td></tr>
<tr><td>14:16</td><td>A verified earlier configuration points to the intended path</td><td>Pause promotion and restore that mapping for one reader</td></tr>
<tr><td>14:19</td><td>The reader sees the exact expected 14:00 keys</td><td>Expand the fix and record the late repair</td></tr>
<tr><td>14:19:50 and 14:29:50</td><td>Two new windows pass strictly before their deadlines</td><td>Close active response after verifying all affected readers</td></tr>
</tbody></table>

<p>Detection took two minutes after the first proven missed promise. A verified repair took nine minutes from that miss. Confidence in sustained recovery took another ten minutes and fifty seconds. The customer report should say which clock it uses. Neither the worker’s completion time nor the start of a rollback is a defensible end to impact without reader evidence.</p>

#### Communicate under uncertainty

<p>At 14:15 a useful draft reads “The 14:00 inventory update is late. The dashboard currently shows 13:50 stock. Please defer replenishment decisions. We are checking the publication path and will update by 14:25 UTC.” This gives a user a safe action. If the original deadline for an update arrives before the investigation finishes, publish a new draft with confirmed scope and the next time. Avoid promising an untested recovery estimate.</p>

#### Design a review that changes the next incident

<p>Ask what made the faulty mapping plausible. Perhaps the release test read the new path directly, while customers followed a stable alias. The deployment evidence was true within its boundary. Add a test through the same alias and an independent age check. Assign the release owner to demonstrate that a wrong mapping blocks promotion before the next rollout. Assign the on-call owner to replay the fault and measure detection delay next week. Close actions only when the regression evidence exists.</p>

### Run the assessment as a team of one

<p>An incident starts when users are affected, which can precede detection. Keep impact start, detection, mitigation, restoration and final reconciliation as different events. A green deployment can coincide with missing historical data. Communicate what has been verified and the next update time while the cause remains uncertain.</p>

#### Assign responsibility

<p>Use an incident lead to set priorities, an operator to make controlled changes and a communicator to maintain updates. In a solo drill explicitly switch roles and record decisions before acting. Declare severity from affected consumers, data integrity and time sensitivity. Protect evidence, then choose a reversible mitigation. Pause publication when continued writes could expand corruption.</p>

#### Investigate competing explanations

<p>An unhealthy downstream dependency and invalid input can happen together. Ask what each hypothesis predicts. A saturated database pool explains a waiting writer. It cannot explain duplicated IDs in an already published file by itself. Split the investigation. Avoid claiming that the last deployment caused both symptoms solely because it preceded them.</p>

#### Define recovery

<p>Prove both the ability to deliver new data and the repair of affected intervals. Reconcile each original key, inspect downstream visibility and wait for two consecutive correct new windows. Keep late recoveries in the historical error budget. Compare actual recovery duration with the objective and document what the observer could not see.</p>

<p>A blameless review describes how information and system behavior made decisions reasonable at the time. Each corrective action needs an owner, a due date and a test that could disprove the fix. “Be more careful” has no test. “Reject a duplicate in the release gate and rehearse rollback every month” does.</p>

#### Check your reasoning

<p>At 14:19, can you erase the miss and close the incident?</p>

<details class="solution"><summary>Compare your answer</summary><p>The repaired result is usable but late. Preserve its original verdict. Tell users which reader has been verified and keep monitoring the others. Apply the agreed two-window recovery rule and separately track completion of preventive work.</p></details>

[Further reading](https://sre.google/workbook/incident-response/)

### Six study days

Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.

**Lead the final shift**

Start with your Week 11 decision rule, release record, and restore checklist. Write the first user update using only the participant evidence through 09:10. Preserve it, then record which claims changed after the controller supplied new evidence.

<a id="day-67"></a>

**Mon · Day 67 · What is your baseline?**

<a id="day-67-block-1"></a>

**Block 1 · Systems troubleshooting · 2 h**

<p><strong>Start:</strong> <a href="#week-12-theory">Opening SRE decision</a> · <a href="https://github.com/fefzoman/distributed-systems-learn/blob/39d7eb45115579672472a5217430a0cf46b246e0/index.html#L628">DS22 · Resilience testing</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<ul><li><strong>DS22</strong> · Inject one failure at a time, then combine two. Capture the control, stop rule, mitigation and retest.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-66">Day 66 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Rebuild the service in a fresh namespace. Verify images, configuration, storage and baseline output.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-67-block-2">Next action →</a></p>

<a id="day-67-block-2"></a>

**Block 2 · Delivery and recovery · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-67-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run CI and promote a known release into prod-sim. Record its artifact identity.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-67-block-3">Next action →</a></p>

<a id="day-67-block-3"></a>

**Block 3 · Incident leadership · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-67-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Write a severity guide, impact statement, update cadence and decision log. Practice a five-minute technical briefing.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a baseline and a prediction. <a href="#day-68">Next action →</a></p>

<a id="day-68"></a>

**Tue · Day 68 · Which fault needs priority?**

<a id="day-68-block-1"></a>

**Block 1 · Systems troubleshooting · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-67">Day 67 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat a Linux memory or file-permission diagnosis without the walkthrough. Capture process and kernel evidence.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-68-block-2">Next action →</a></p>

<a id="day-68-block-2"></a>

**Block 2 · Delivery and recovery · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-68-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Introduce a configuration regression. Roll back and verify the data contract after the rollback.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-68-block-3">Next action →</a></p>

<a id="day-68-block-3"></a>

**Block 3 · Incident leadership · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-68-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run a short tabletop exercise for simultaneous queue growth and exporter failure. Prioritize user impact.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a failing example and the first disconfirming observation. <a href="#day-69">Next action →</a></p>

<a id="day-69"></a>

**Wed · Day 69 · Has recovery finished?**

<a id="day-69-block-1"></a>

**Block 1 · Systems troubleshooting · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-68">Day 68 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat a Service, scheduling or probe diagnosis from events and network observations.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-69-block-2">Next action →</a></p>

<a id="day-69-block-2"></a>

**Block 2 · Delivery and recovery · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-69-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Restore a clean database and replay missing batches. Compare measured recovery with the agreed objective.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-69-block-3">Next action →</a></p>

<a id="day-69-block-3"></a>

**Block 3 · Incident leadership · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-69-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Prepare an incident report template with evidence, contributing factors, prevention and owners.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a controlled comparison and the evidence that changed your decision. <a href="#day-70">Next action →</a></p>

<a id="day-70"></a>

**Thu · Day 70 · What remains unproven?**

<a id="day-70-block-1"></a>

**Block 1 · Systems troubleshooting · 2 h**

<p><strong>Start:</strong> <a href="https://github.com/fefzoman/perfomance-learn/blob/f3be3b223f951e069976797f421dd9822edf29f2/index.html#L465">PERF20 · Performance regression</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<ul><li><strong>PERF20</strong> · Repeat a fixed workload against two builds and apply a latency and correctness gate with variance recorded.</li></ul><p>Use only these sections; apply the evidence to the task below, not a separate sibling submission.</p>

<p><strong>Bring:</strong> <a href="#day-69">Day 69 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Trace a delayed batch across metrics, logs, database rows and a request trace. Identify the first incorrect transition.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-70-block-2">Next action →</a></p>

<a id="day-70-block-2"></a>

**Block 2 · Delivery and recovery · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-70-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Review Terraform and the AWS design. Document which assumptions need a real staging environment.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-70-block-3">Next action →</a></p>

<a id="day-70-block-3"></a>

**Block 3 · Incident leadership · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-70-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Rehearse an interview explanation of one Linux, one Kubernetes and one reliability trade-off. Identify gaps to retest.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Save a recovery check and one unresolved risk. <a href="#day-71">Next action →</a></p>

<a id="day-71"></a>

**Fri · Day 71 · Integrated rehearsal**

<a id="day-71-block-1"></a>

**Block 1 · Control · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-70">Day 70 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Run the chapter experiment. Establish a clean baseline and record the input set and version. Demonstrate the full workflow from a clean lab.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-71-block-2">Next action →</a></p>

<a id="day-71-block-2"></a>

**Block 2 · Experiment · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-71-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Rehearse roles and evidence collection with a known fault of your choice. Do not open Saturday’s incident evidence or controller yet.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-71-block-3">Next action →</a></p>

<a id="day-71-block-3"></a>

**Block 3 · Repeat · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-71-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Repeat the highest-risk step with one changed condition. Record the difference and return the lab to its baseline.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. Keep a timestamped control, failure and recovery trace for tomorrow’s assessment. <a href="#day-72">Next action →</a></p>

<a id="day-72"></a>

**Sat · Day 72 · Independent assessment**

<a id="day-72-block-1"></a>

**Block 1 · Lab conclusion · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-71">Day 71 evidence</a> <strong>Budget:</strong> 15 min reading, 90 min drill, 15 min evidence.</p>

<p><strong>Task:</strong> Run the 90-minute participant brief with a controller, or use the deterministic controller prompts solo. Save a timed record; keep the solution closed.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An incident record with independent recovery evidence and two tested preventive changes. <a href="#day-72-block-2">Next action →</a></p>

<a id="day-72-block-2"></a>

**Block 2 · Practical test · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-72-block-1">Block 1 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Independently grade the run: release decision, status update, reconciliation, two new on-time windows, timeline, follow-up and regression tests.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An incident record with independent recovery evidence and two tested preventive changes. <a href="#day-72-block-3">Next action →</a></p>

<a id="day-72-block-3"></a>

**Block 3 · Review · 2 h**

<p><strong>Start:</strong> <a href="#week-12-lab">Week 12 starting section</a> · <a href="#week-12-lab">Offline practice and controls</a></p>

<p><strong>Bring:</strong> <a href="#day-72-block-2">Block 2 evidence</a> <strong>Budget:</strong> 30 min reading (split among starts), 75 min practice, 15 min evidence.</p>

<p><strong>Task:</strong> Deliver a reproducible repository, architecture diagram, dashboard, rollback and restore runbooks, a brief postmortem and a ranked list of remaining gaps.</p>

<p><strong>Stop:</strong> Stop when you can reproduce the requested result against your prediction, or at 120 min with the failed step and next check recorded.</p>

<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. An incident record with independent recovery evidence and two tested preventive changes. <a href="#week-12-pass">Next action →</a></p>

Supporting lessons · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17 · linux systems deep dive</a> · <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/24-monitoring-and-alerting.html">L24 · monitoring and alerting</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html">K16 · troubleshooting</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17 · pipeline recovery</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/incident-response/index.html">K23 · incident response</a> · <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kubernetes · Pipeline reference</a>

<a id="week-12-lab"></a>

### Homelab

Start in the repository root unless the command sheet specifies another directory.

<p>Open the <a href="homelabs/incident/BRIEF.md">90-minute participant brief</a> and <a href="homelabs/incident/evidence.json">initial evidence</a>. Ask a facilitator to run the controller, or use the solo prompts. Save your independent reconciliation, release decision, draft status, timeline and owned review. Do not open the solution early.</p>

<details><summary>Facilitator only · controller and solution</summary><p>Use the <a href="homelabs/incident/SOLUTION.md">controller guide and rubric notes</a>. The lab is a simulation and resets on every invocation; it does not replace an independent disposable-cluster retest.</p></details>

<a id="week-12-pass"></a>

### Assessment

Lead the timed two-fault drill, record what was known at each decision and show a safe mitigation. Reconcile historical outcomes and two new windows, then rerun both preventive tests on changed inputs.

Complete the final assessment with unfamiliar inputs. Keep the incident record as a baseline for the next rehearsal.

[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#final-assessment)

## Final assessment

<p>Use your <a href="#day-72">Day 72</a> response record. Score what you actually demonstrated, preserve the historical miss, and turn gaps into a retest plan. An optional live retest uses only a clean disposable namespace and new inputs.</p>

### Five outcomes, four points each

<ol><li>Identify the failed interval and estimate impact from an independent schedule.</li><li>Isolate the first failing layer and rule out one alternative with evidence.</li><li>Choose a reversible mitigation, announce the decision in a draft and rehearse rollback.</li><li>Reconcile IDs and amounts, then observe two new on-time windows.</li><li>Write a timeline and assign a preventive change with an acceptance test.</li></ol>

<p>For each outcome give zero for absent, one for an explanation, two for simulation, three for a guided live run and four for an independent live run. Suggested live pass mark is 16/20 with at least three for mitigation and recovery. Use the participant brief rubric to score the tabletop separately and label that result SIMULATED.</p>

<p><a href="templates/incident.md">Incident template</a> · <a href="templates/objective.md">Objective template</a> · <a href="templates/release.md">Release record</a></p>
