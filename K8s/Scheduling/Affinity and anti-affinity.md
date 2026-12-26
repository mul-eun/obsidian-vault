---
tags:
  - k8s
  - scheduling
  - affinity
  - anti-affinity
aliases:
  - node affinity
  - nodeAffinity
  - anti-affinity
description: Place pods on nodes with expressions (In, NotIn, Exists), required or preferred
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#affinity-and-anti-affinity
Lab: https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/82f88613-8cc6-458d-8e29-e55154890fc7?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# 🧲 Affinity and anti-affinity

- same goal as [[Node Selectors]], but with **expressions**: "Large **or** Medium", "**not** Small"
- can be a hard rule or just a preference

## YAML

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: data-processor
spec:
  containers:
    - name: data-processor
      image: data-processor
  affinity:
    nodeAffinity:
      requiredDuringSchedulingIgnoredDuringExecution:
        nodeSelectorTerms:
          - matchExpressions:
              - key: size           # label on the node
                operator: In
                values:
                  - Large
                  - Medium
```

## How it works

| Operator | Matches when the label | `values` |
|---|---|---|
| `In` | is one of the list | yes |
| `NotIn` | is none of the list, or is missing | yes |
| `Exists` | is there, any value | no |
| `DoesNotExist` | is not there | no |

- several `matchExpressions` → **all** must match
- several `nodeSelectorTerms` → **one** is enough

Read the long names in two halves:

| Type | No matching node (**scheduling**) | Label changes later (**execution**) |
|---|---|---|
| `requiredDuringSchedulingIgnoredDuringExecution` | pod stays `Pending` | pod keeps running |
| `preferredDuringSchedulingIgnoredDuringExecution` | pod goes to any other node | pod keeps running |

- `preferred...` has a different shape: a list with `weight` (1–100) and `preference`

```yaml
preferredDuringSchedulingIgnoredDuringExecution:
  - weight: 50
    preference:
      matchExpressions:
        - key: size
          operator: NotIn
          values:
            - Small
```

- `podAffinity` / `podAntiAffinity` → same idea, but looks at the labels of **pods already running**, e.g. keep two replicas off the same node

## Commands

```bash
k get nodes --show-labels
k explain pod.spec.affinity.nodeAffinity --recursive    # field names, handy in the exam
k describe pod <name>                                   # Events: why it is Pending
```

## Watch out

> [!warning] Affinity attracts, it does not repel
> It sends **this** pod to a node, but doesn't keep **other** pods away. To reserve a node, add [[Taints and tolerations|a taint]] too.

- one exact match → a [[Node Selectors|nodeSelector]] is shorter

## Check yourself

> [!question]- How do you place a pod on any node that is NOT Small?
> Node affinity with `operator: NotIn` and `values: [Small]`.

> [!question]- What does "IgnoredDuringExecution" mean?
> Once the pod runs, label changes on the node don't affect it.

> [!question]- Required or preferred: what happens if no node matches?
> Required: the pod stays `Pending`. Preferred: it goes to any available node.
