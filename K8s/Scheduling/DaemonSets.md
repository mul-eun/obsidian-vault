---
tags:
  - k8s
  - scheduling
  - notRTFM
aliases:
  - DaemonSet
description: One copy of a pod on every node
Documentation: https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/
Lab: https://uklabs.kodekloud.com/topic/practice-test-daemonsets-2/
---
# 👾 DaemonSets

- runs **one copy** of a [[pod]] on every node, or on every node you select
- node added → gets a pod; node removed → its pod goes too
- used for log collectors, monitoring agents, storage and network plugins ([[kube-proxy]] is one)

## YAML

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: log-agent
spec:
  selector:
    matchLabels:
      app: log-agent
  template:
    metadata:
      labels:
        app: log-agent
    spec:
      containers:
        - name: log-agent
          image: fluent/fluent-bit
```

- same as a [[ReplicaSets|ReplicaSet]], without `replicas`

## How it works

- the DaemonSet controller makes one pod per node, with a node affinity for exactly that node
- the default [[kube scheduler|scheduler]] then places it
- only some nodes → add a [[Node Selectors|nodeSelector]] or [[Affinity and anti-affinity|affinity]] to the template

## Commands

```bash
k get ds -A
k describe ds log-agent
k rollout status ds/log-agent

# there is no "k create daemonset": start from a Deployment
k create deploy log-agent --image=fluent/fluent-bit --dry-run=client -o yaml > ds.yaml
# then: kind: DaemonSet, and delete replicas, strategy and status
```

## Watch out

- can't be scaled: the number of nodes decides
- no pod on the control plane → it needs a [[Taints and tolerations|toleration]] for the control-plane taint

## Check yourself

> [!question]- How many pods does a DaemonSet run on 5 nodes?
> 5, if no taint or selector excludes a node.

> [!question]- What is the difference from a ReplicaSet?
> A ReplicaSet runs N copies anywhere. A DaemonSet runs one per node.

See also: [[Static Pods#How it works|DaemonSet or static pod?]]
