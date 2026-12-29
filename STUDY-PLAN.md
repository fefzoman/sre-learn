# What to study across the three repositories

[Open day 1](CURRICULUM.md#day-1) · [Set up the lab](CURRICULUM.md#setup) · [SRE theory](CURRICULUM.md)

Use one row per week. L, C and K are lesson numbers in linux, c-learn and k8s-learn. Follow the selected sections and stop when you can demonstrate the weekly result. Repeated numbers mean a new exercise or a review.

Weeks 1–4 mix Linux, C and Kubernetes every Monday through Thursday, two hours each. Friday combines the three tracks. Saturday is for recovery, assessment and notes. Weeks 5–12 reuse those skills inside the scheduled platform, observability, cloud and Go blocks. C becomes a reference implementation. The plan stays at 36 hours a week.

The lesson numbers below open pinned GitHub source. For rendered lessons, open the downloaded **index.html**, choose **Progress → Local lessons**, then **Three-repo plan**. Select a day for exact sections, commands and evidence.

## Twelve-week map

| Week | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [01 · Process to Pod](#plan-01) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/01-linux-overview.html">L01</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html">L05</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/02-shell-and-text-tools.html">L02</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/13-building-software.html">L13</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/00-getting-started.html">C00</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/01-model-and-tools.html">C01</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/02-numbers.html">C02</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/03-expressions.html">C03</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/04-objects-addresses.html">C04</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/05-pointers.html">C05</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/06-arrays.html">C06</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/07-lifetime.html">C07</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html">C11</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/12-compilation-units.html">C12</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/linux-and-containers/index.html">K01</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/api-and-reconciliation/index.html">K02</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html">K03</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05</a> |
| [02 · Correct files and persistent state](#plan-02) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/03-filesystems.html">L03</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/06-users-groups-permissions.html">L06</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/14-linux-file-io-in-c.html">L14</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/08-storage-and-devices.html">L08</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/06-arrays.html">C06</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/07-lifetime.html">C07</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/08-allocation.html">C08</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/09-strings.html">C09</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/10-struct-layout.html">C10</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html">C11</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/18-project.html">C18</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html">K03</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/linux-and-pod-security/index.html">K20</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12</a> |
| [03 · Resource limits and shutdown](#plan-03) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/09-boot-services-and-logs.html">L09</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/05-linux-processes.html">L05</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/A4-memory-addressing-and-virtual-memory.html">LA4</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/15-linux-processes-and-threads-in-c.html">L15</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/18-profiling-and-tracing.html">L18</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/labs/report-service/diagnose.py">Ldiag</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/14-undefined-behavior.html">C14</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/19-threads-atomics.html">C19</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/24-control-concurrency.html">C24</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/08-allocation.html">C08</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html">C15</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/30-signal-worker.html">C30</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/pod-lifecycle/index.html">K03</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html">K04</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/placement-and-eviction/index.html">K06</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07</a> |
| [04 · Network path and delivery](#plan-04) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html">L10</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html">L16</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/13-linker-abi.html">C13</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/21-stream-formats.html">C21</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html">C28</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/31-address-resolution-tcp.html">C31</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/11-io-errors.html">C11</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html">K09</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html">K04</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/ingress-gateway-tls/index.html">K11</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html">K16</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> |
| [05 · Surviving a lost node](#plan-05) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/25-platform-operations.html">L25</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/30-signal-worker.html">C30</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/placement-and-eviction/index.html">K06</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/helm-kustomize-operators/index.html">K13</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/identity-and-access/index.html">K08</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/network-policy/index.html">K10</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12</a> |
| [06 · Measuring a missed interval](#plan-06) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/24-monitoring-and-alerting.html">L24</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/18-profiling-and-tracing.html">L18</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> |
| [07 · Dependency and recovery map](#plan-07) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/10-networking.html">L10</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/23-storage-and-file-service-operations.html">L23</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/25-platform-operations.html">L25</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/identity-and-access/index.html">K08</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12</a> |
| [08 · Controlled deployment](#plan-08) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/25-platform-operations.html">L25</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html">C15</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/control-loop/deployments/index.html">K04</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/helm-kustomize-operators/index.html">K13</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/linux-and-pod-security/index.html">K20</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/supply-chain/index.html">K22</a> |
| [09 · A bounded observer](#plan-09) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/16-linux-ipc-sockets-and-terminals.html">L16</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/18-profiling-and-tracing.html">L18</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/28-systems-boundaries.html">C28</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/31-address-resolution-tcp.html">C31</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/service-discovery/index.html">K09</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> |
| [10 · Restoration and replay](#plan-10) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/23-storage-and-file-service-operations.html">L23</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/batch-and-node-workloads/index.html">K05</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/networking-storage/persistent-storage/index.html">K12</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kcap</a> |
| [11 · Overload and release policy](#plan-11) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/19-benchmarking-and-capacity.html">L19</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/20-resource-and-cloud-performance.html">L20</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/25-engineering.html">C25</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/workload-operations/capacity-and-autoscaling/index.html">K07</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> |
| [12 · Independent incident](#plan-12) | <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/17-linux-systems-deep-dive.html">L17</a> <a href="https://github.com/fefzoman/linux/blob/ca536db95bbcd011d5d1ea53d417cf435885128c/24-monitoring-and-alerting.html">L24</a> | <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/15-debugging.html">C15</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/29-file-records.html">C29</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/30-signal-worker.html">C30</a> <a href="https://github.com/fefzoman/c-learn/blob/551fb65622644b5a888488e3d5cab3757e185a85/lessons/31-address-resolution-tcp.html">C31</a> | <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/administration-recovery/troubleshooting/index.html">K16</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/cka-readiness/pipeline-recovery/index.html">K17</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/modules/platform-security/incident-response/index.html">K23</a> <a href="https://github.com/fefzoman/k8s-learn/blob/e65ac7f3aaef21a32b3e601b19d7d76113848fab/capstone/README.md">Kcap</a> |

<a id="plan-01"></a>

## 01 · Process to Pod

[Study the SRE chapter](CURRICULUM.md#week-01) · [Run the lab](CURRICULUM.md#lab-01)

- **Linux** · Trace a child process, redirect stderr, follow fork and exec, and inspect a Make rebuild. Use L17 only for safe publication.
- **C** · Compile a small program. Trace pass-by-value, pointer targets, array bounds and lifetime. Read only the EOF and header examples in C11 and C12.
- **Kubernetes** · Start core. Follow a process into a Pod, repair a Service selector and distinguish a Job attempt from a new delivery.

| Day | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [1 · Mon](CURRICULUM.md#day-1) | Inspect PID, PPID and TTY | Compile and trace program exit | Start core and inspect the container |
| [2 · Tue](CURRICULUM.md#day-2) | Redirect stdout and stderr | Pass arguments and detect EOF | Compare image failure with exit 7 |
| [3 · Wed](CURRICULUM.md#day-3) | Compare fork and exec | Draw objects and pointer targets | Repair the selector and follow reconciliation |
| [4 · Thu](CURRICULUM.md#day-4) | Predict Make rebuilds | Pass arrays with lengths and split files | Compare a Job with a Deployment |
| [5 · Fri](CURRICULUM.md#day-5) | Trace stdin and exit status | Count three fixture files | Inspect Job retries |
| [6 · Sat](CURRICULUM.md#day-6) | Preserve last good output | Explain why sorting accepts duplicates | Diagnose a failed Job |

**Weekly test** · Explain why both a valid file and a duplicate return zero. Show the process exit, Pod state and Job history.

[Back to the map ↑](#twelve-week-map)

<a id="plan-02"></a>

## 02 · Correct files and persistent state

[Study the SRE chapter](CURRICULUM.md#week-02) · [Run the lab](CURRICULUM.md#lab-02)

- **Linux** · Follow a pathname to an inode and an open descriptor. Test permissions as an ordinary user, inspect mounts and publish by rename.
- **C** · Revisit arrays and lifetime. Implement a strict three-ID file checker using explicit ownership, byte lengths and separate content and I/O errors. Use the C18 parser for comparison.
- **Kubernetes** · Trace a ConfigMap update and effective UID. Move from core to fleet for K12 A. Compare emptyDir with a PVC across Pod replacement.

| Day | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [7 · Mon](CURRICULUM.md#day-7) | Hold a descriptor across rename | Draw object lifetime and ownership | Compare init completion and readiness |
| [8 · Tue](CURRICULUM.md#day-8) | Reproduce a denied read | Model byte strings and record counts | Compare mounted and environment config |
| [9 · Wed](CURRICULUM.md#day-9) | Copy bytes and check failures | Validate exact IDs, report both defects | Compare file modes and exit codes |
| [10 · Thu](CURRICULUM.md#day-10) | Identify the backing mount | Run 13 checker cases | Enable fleet CSI and inspect claims |
| [11 · Fri](CURRICULUM.md#day-11) | Inspect access and retained data | Stage output after validation | Compare PVC with emptyDir |
| [12 · Sat](CURRICULUM.md#day-12) | Diagnose permissions | Distinguish malformed and unreadable | Recover a claim and define a batch key |

**Weekly test** · Pass all 13 checker fixtures and explain which data survived replacement. Show how an otherwise correct stale report can still fail delivery.

[Back to the map ↑](#twelve-week-map)

<a id="plan-03"></a>

## 03 · Resource limits and shutdown

[Study the SRE chapter](CURRICULUM.md#week-03) · [Run the lab](CURRICULUM.md#lab-03)

- **Linux** · Read unit logs, trace TERM, compare virtual and resident memory, then correlate cgroup counters with the report-service timing log.
- **C** · Use the shared-state introduction, signal flags and sanitizers. Touch allocated memory. Finish one active unit after TERM and start no new work.
- **Kubernetes** · Use core for termination and rollout. Undo one stalled revision. On fleet compare requests, CPU throttling and memory limits in K07 A.

| Day | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [13 · Mon](CURRICULUM.md#day-13) | Inspect a unit, logs and TERM | Trace the stop flag | Trace grace and preStop |
| [14 · Tue](CURRICULUM.md#day-14) | Measure virtual size and RSS | Touch allocated pages and test bounds | Observe a rollout under traffic |
| [15 · Wed](CURRICULUM.md#day-15) | Inspect CPU quota and throttling | Finish active work after TERM | Undo a stalled rollout |
| [16 · Thu](CURRICULUM.md#day-16) | Trace a slow report | Debug invalid indexing | Trace placement and limits |
| [17 · Fri](CURRICULUM.md#day-17) | Read resource counter deltas | Keep the same workload | Separate CPU and memory failures |
| [18 · Sat](CURRICULUM.md#day-18) | Correlate report timings | Save a regression case | Diagnose a missed deadline |

**Weekly test** · Distinguish a clean stop, a forced stop and resource pressure with a timeline. Show which evidence rules out a competing explanation.

[Back to the map ↑](#twelve-week-map)

<a id="plan-04"></a>

## 04 · Network path and delivery

[Study the SRE chapter](CURRICULUM.md#week-04) · [Run the lab](CURRICULUM.md#lab-04)

- **Linux** · Trace routes, name lookup, TCP, HTTP and TLS. Measure lookup and connect times. Use the local socketpair lab for EOF.
- **C** · Read the linking and stream excerpts. Resolve names, try addresses, close descriptors and validate only the fresh body of a successful fetch.
- **Kubernetes** · Trace Service selection, EndpointSlices, readiness and ingress on fleet. Use K16 for diagnosis and K17 for the expected interval ledger.

| Day | Linux | C | Kubernetes |
| --- | --- | --- | --- |
| [19 · Mon](CURRICULUM.md#day-19) | Trace routes and DNS | Resolve and release addresses | Compare short and qualified names |
| [20 · Tue](CURRICULUM.md#day-20) | Compare connection success and refusal | Iterate addresses and handle EOF | Trace Pod IP, ClusterIP and Service |
| [21 · Wed](CURRICULUM.md#day-21) | Measure request stages | Bound a probe and verify bytes | Separate readiness and data quality |
| [22 · Thu](CURRICULUM.md#day-22) | Compare listener and edge paths | Prevent stale body reuse | Route by host and check TLS |
| [23 · Fri](CURRICULUM.md#day-23) | Collect five control observations | Reject the duplicate on HTTP 200 | Inject five isolated faults |
| [24 · Sat](CURRICULUM.md#day-24) | Rebuild the baseline | Prove correct results twice | Resolve two incidents and write a runbook |

**Weekly test** · Separate DNS, selector, port, readiness and invalid-content failures. Restore two faults in a clean namespace and verify the reader twice.

[Back to the map ↑](#twelve-week-map)

<a id="plan-05"></a>

## 05 · Surviving a lost node

[Study the SRE chapter](CURRICULUM.md#week-05) · [Run the lab](CURRICULUM.md#lab-05)

- **Linux** · Compare node reservations and actual resource use. Identify which replicas share one failure domain.
- **C** · Reuse the week 3 worker as the workload. Measure shutdown time during a voluntary disruption.
- **Kubernetes** · Use a separate fleet-drain profile for placement and drain. Render Helm, measure HPA scale-out, verify scoped RBAC and network policy. Revisit storage on fleet only.

- [Day 25 · What capacity is allocatable?](CURRICULUM.md#day-25)
- [Day 26 · Which constraint binds?](CURRICULUM.md#day-26)
- [Day 27 · What survives a drain?](CURRICULUM.md#day-27)
- [Day 28 · How long to scale?](CURRICULUM.md#day-28)
- [Day 29 · Integrated rehearsal](CURRICULUM.md#day-29)
- [Day 30 · Independent assessment](CURRICULUM.md#day-30)

**Weekly test** · Show whether the deployed service can sustain demand after losing its busiest node. Save the scheduler evidence and the recovery time.

[Back to the map ↑](#twelve-week-map)

<a id="plan-06"></a>

## 06 · Measuring a missed interval

[Study the SRE chapter](CURRICULUM.md#week-06) · [Run the lab](CURRICULUM.md#lab-06)

- **Linux** · Calculate error rate, trace one request and distinguish a stopped observer from a real absence.
- **C** · Reuse the checker as a controlled source of valid and invalid results. Preserve separate outcomes for bad data and unreadable input.
- **Kubernetes** · Schedule a CronJob and run an independent verifier. Join the expected intervals to published outputs. Compare this result with resource health.

- [Day 31 · What should you measure?](CURRICULUM.md#day-31)
- [Day 32 · Where is the denominator?](CURRICULUM.md#day-32)
- [Day 33 · What does silence mean?](CURRICULUM.md#day-33)
- [Day 34 · Is the page actionable?](CURRICULUM.md#day-34)
- [Day 35 · Integrated rehearsal](CURRICULUM.md#day-35)
- [Day 36 · Independent assessment](CURRICULUM.md#day-36)

**Weekly test** · Account for four good, one invalid and one missing batch. Stop telemetry separately and prove that it triggers a different diagnosis.

[Back to the map ↑](#twelve-week-map)

<a id="plan-07"></a>

## 07 · Dependency and recovery map

[Study the SRE chapter](CURRICULUM.md#week-07) · [Run the lab](CURRICULUM.md#lab-07)

- **Linux** · Trace lookup and routing, separate backup from replication and mark shared failure boundaries.
- **C** · Reuse a known-good fixture and the checker as a post-restore content check. Verify identity and age separately.
- **Kubernetes** · Map service identity and storage to a cloud design. Rehearse the local recovery path and measure how long the reader remains impaired.

- [Day 37 · Which dependencies are critical?](CURRICULUM.md#day-37)
- [Day 38 · Can the worker reach storage?](CURRICULUM.md#day-38)
- [Day 39 · Which identity grants access?](CURRICULUM.md#day-39)
- [Day 40 · How would you recover?](CURRICULUM.md#day-40)
- [Day 41 · Integrated rehearsal](CURRICULUM.md#day-41)
- [Day 42 · Independent assessment](CURRICULUM.md#day-42)

**Weekly test** · Deliver a dependency map, recovery time and data-loss targets, and Terraform test evidence. Identify what a mock cannot prove.

[Back to the map ↑](#twelve-week-map)

<a id="plan-08"></a>

## 08 · Controlled deployment

[Study the SRE chapter](CURRICULUM.md#week-08) · [Run the lab](CURRICULUM.md#lab-08)

- **Linux** · Keep the last verified result and test a reversible service rollout.
- **C** · Turn one duplicate into a regression test. Fail the build when the checker accepts bad data.
- **Kubernetes** · Compare rollout and canary evidence. Render the chart, verify the runtime user, pin the candidate and restore image plus configuration.

- [Day 43 · What enters a release?](CURRICULUM.md#day-43)
- [Day 44 · Can the gate stop a defect?](CURRICULUM.md#day-44)
- [Day 45 · Which bytes were tested?](CURRICULUM.md#day-45)
- [Day 46 · Can you reverse the change?](CURRICULUM.md#day-46)
- [Day 47 · Integrated rehearsal](CURRICULUM.md#day-47)
- [Day 48 · Independent assessment](CURRICULUM.md#day-48)

**Weekly test** · Demonstrate hold, reject and promote decisions. Leave the previous output intact after rejection.

[Back to the map ↑](#twelve-week-map)

<a id="plan-09"></a>

## 09 · A bounded observer

[Study the SRE chapter](CURRICULUM.md#week-09) · [Run the lab](CURRICULUM.md#lab-09)

- **Linux** · Trace the wait between sending a request and receiving a result. Separate transport delay from local processing.
- **C** · Reuse the C client as a control for the Go implementation. Compare deadline, EOF and malformed response behavior.
- **Kubernetes** · Run the observer as a Job. Probe the Service from the correct client namespace and verify each delivery by key.

- [Day 49 · Who owns the work?](CURRICULUM.md#day-49)
- [Day 50 · How much work fits?](CURRICULUM.md#day-50)
- [Day 51 · What happens on timeout?](CURRICULUM.md#day-51)
- [Day 52 · Does the probe terminate cleanly?](CURRICULUM.md#day-52)
- [Day 53 · Integrated rehearsal](CURRICULUM.md#day-53)
- [Day 54 · Independent assessment](CURRICULUM.md#day-54)

**Weekly test** · Compare C and Go verdicts. Demonstrate the four-worker ceiling and cancellation with a full queue.

[Back to the map ↑](#twelve-week-map)

<a id="plan-10"></a>

## 10 · Restoration and replay

[Study the SRE chapter](CURRICULUM.md#week-10) · [Run the lab](CURRICULUM.md#lab-10)

- **Linux** · Separate the snapshot time, restore completion and first verified read. Identify the independent replay source.
- **C** · Reuse the checker to explain the limits of file validation. Use SQL to verify business keys and amounts.
- **Kubernetes** · Run the pipeline recovery drill. Restart a worker after commit and verify the restored PostgreSQL ledger after replay.

- [Day 55 · Which key identifies an effect?](CURRICULUM.md#day-55)
- [Day 56 · What if the receipt is lost?](CURRICULUM.md#day-56)
- [Day 57 · Can a backup restore the truth?](CURRICULUM.md#day-57)
- [Day 58 · How do you catch up safely?](CURRICULUM.md#day-58)
- [Day 59 · Integrated rehearsal](CURRICULUM.md#day-59)
- [Day 60 · Independent assessment](CURRICULUM.md#day-60)

**Weekly test** · Reconcile ten IDs, three identical retries and a conflicting retry. Show the missing keys before repair and zero extra effects after replay.

[Back to the map ↑](#twelve-week-map)

<a id="plan-11"></a>

## 11 · Overload and release policy

[Study the SRE chapter](CURRICULUM.md#week-11) · [Run the lab](CURRICULUM.md#lab-11)

- **Linux** · Run a load ramp and measure spare useful throughput, queue age and startup delay.
- **C** · Use the profiling section to time the checker separately from queueing and I/O. Retain the same fixtures across runs.
- **Kubernetes** · Compare fixed replicas and autoscaling. Protect new scheduled work while draining replay backlog.

- [Day 61 · What is useful throughput?](CURRICULUM.md#day-61)
- [Day 62 · Which resource saturates first?](CURRICULUM.md#day-62)
- [Day 63 · Will the backlog drain?](CURRICULUM.md#day-63)
- [Day 64 · Is there room to release?](CURRICULUM.md#day-64)
- [Day 65 · Integrated rehearsal](CURRICULUM.md#day-65)
- [Day 66 · Independent assessment](CURRICULUM.md#day-66)

**Weekly test** · Compare predicted and measured drain time. Decide whether to release at 21 and 22 bad windows.

[Back to the map ↑](#twelve-week-map)

<a id="plan-12"></a>

## 12 · Independent incident

[Study the SRE chapter](CURRICULUM.md#week-12) · [Run the lab](CURRICULUM.md#lab-12)

- **Linux** · Reproduce a process or permission failure and trace one affected request from the alert to its cause.
- **C** · Choose the smallest existing regression test that distinguishes bad data, interrupted work or transport failure. Retest with changed input.
- **Kubernetes** · Rebuild the pipeline, inject two independent faults and rehearse mitigation, verification and communication.

- [Day 67 · What is your baseline?](CURRICULUM.md#day-67)
- [Day 68 · Which fault needs priority?](CURRICULUM.md#day-68)
- [Day 69 · Has recovery finished?](CURRICULUM.md#day-69)
- [Day 70 · What remains unproven?](CURRICULUM.md#day-70)
- [Day 71 · Integrated rehearsal](CURRICULUM.md#day-71)
- [Day 72 · Independent assessment](CURRICULUM.md#day-72)

**Weekly test** · Lead a 90-minute drill. Repair the affected keys, observe two fresh correct intervals and demonstrate two preventive tests.

[Back to the map ↑](#twelve-week-map)

## What can wait

Leave Linux L04, L07, L11–12, L21–22 and the remaining appendices for later. Defer C16–17, C20, C22–23 and C26–27. Defer Kubernetes K14–15, K18–19, K21 and K24. This includes the certification mocks. Return to a deferred topic if it blocks a lab. LA4 is the Linux virtual memory appendix. Ldiag is the report-service diagnostic. Kcap is the pipeline reference.
