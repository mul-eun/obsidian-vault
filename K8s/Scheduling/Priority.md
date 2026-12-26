---
tags:
  - k8s
  - scheduling
  - notRTFM
aliases:
  - PriorityClass
  - preemption
description: Which pods go first when the cluster is full
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/
Lab: https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/27f721e6-1860-4c20-b06f-4a880b921da8
---
# 🥇 Priority

- decides which [[pod]] goes first when there isn't enough room
- a `PriorityClass` holds the number, the pod refers to it by name
- cluster-wide, not namespaced

## YAML

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority
value: 1000000              # higher = more important, max 1 billion
globalDefault: false        # true → used by pods that don't name a class
preemptionPolicy: PreemptLowerPriority
description: Important apps
```

```yaml
# in the pod
spec:
  priorityClassName: high-priority
```

## How it works

1. waiting pods are sorted by priority, highest first
2. no node has room → the [[kube scheduler|scheduler]] **evicts** lower-priority pods to make some (preemption)

| `preemptionPolicy` | Goes first in the queue | Evicts others |
|---|---|---|
| `PreemptLowerPriority` (default) | yes | yes |
| `Never` | yes | no, waits for room |

- no class → priority `0`
- built in, for system pods: `system-cluster-critical`, `system-node-critical` (about 2 billion)

## Commands

```bash
k get pc
k create pc high-priority --value=1000000 --description="Important apps"
k get pods -o custom-columns=NAME:.metadata.name,PRIORITY:.spec.priority
```

## Watch out

- only one class can have `globalDefault: true`
- a new or changed default doesn't affect pods that already exist
- `value` can't be changed → delete and recreate the class

## Check yourself

> [!question]- The cluster is full and you create a high-priority pod. What happens?
> Lower-priority pods are evicted to make room, unless its class says `preemptionPolicy: Never`.

> [!question]- What priority does a pod have by default?
> `0`, unless a class is marked `globalDefault`.

See also: [PriorityClass API reference](https://kubernetes.io/docs/reference/kubernetes-api/scheduling/priority-class-v1/)
