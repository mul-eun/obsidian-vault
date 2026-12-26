---
tags:
  - k8s
  - monitoring
aliases:
  - metrics server
  - k top
description: CPU and memory use of nodes and pods with Metrics Server
Documentation: https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/
Lab: https://uklabs.kodekloud.com/topic/practice-test-monitor-cluster-components-2/
---
# 📊 Monitoring cluster components

- **Metrics Server** → current CPU and memory of nodes and pods, for `k top` and autoscaling
- not installed by default, one per cluster

## How it works

```mermaid
flowchart LR
    P[pods] --> C["cAdvisor<br/>inside the kubelet"] --> K["kubelet API"] --> M["Metrics Server<br/>in memory"] --> A["kube-apiserver"] --> T["k top"]
```

- cAdvisor is part of the [[kubelet]] and measures the containers on its node
- Metrics Server collects from every kubelet and keeps **only the latest values**

## Commands

```bash
minikube addons enable metrics-server       # minikube
k apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml   # other clusters

k top node
k top pod -A --sort-by=memory               # or cpu
k top pod <name> --containers
```

## Watch out

- no history, graphs or alerts → that needs something like Prometheus
- `Metrics API not available` → not installed, or not ready yet (give it a minute)
- `k top` shows real use; the [[kube scheduler|scheduler]] looks at [[Resource requirements|requests]] instead

## Check yourself

> [!question]- Which part measures the containers?
> cAdvisor, inside the kubelet.

> [!question]- Can Metrics Server show yesterday's CPU use?
> No, it only keeps the latest values in memory.

> [!question]- How do you find the pod that uses the most CPU?
> `k top pod -A --sort-by=cpu`

See also: [[Application Logs]]
