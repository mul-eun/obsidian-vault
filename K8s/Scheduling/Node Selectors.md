---
tags:
  - k8s
  - scheduling
aliases:
  - nodeSelector
  - node selector
description: Pin pods to nodes with matching labels
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#nodeselector
Lab:
---
# 🎯 Node Selectors

- by default a [[pod]] can land on **any** node, but nodes are not all equal
- `nodeSelector` → only nodes with this **exact label**, e.g. a heavy pod on the big node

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
  nodeSelector:
    size: Large             # label on the node
```

## How it works

1. label the node
2. ask for that label in the pod
3. the [[kube scheduler|scheduler]] only considers nodes that have it

```mermaid
flowchart LR
    P["pod<br/>nodeSelector: size=Large"] --> L["node01<br/>size=Large"]
    P -. "no match" .-> M["node02<br/>size=Medium"]
    P -. "no match" .-> S["node03<br/>size=Small"]
```

## Commands

```bash
k label node node01 size=Large
k get nodes -L size                 # size as a column
k get nodes --show-labels
```

- more on labels → [[Labels and Selectors]]

## Watch out

- no node has the label → pod stays `Pending`
- exact match only: no "Large **or** Medium", no "**not** Small" → use [[Affinity and anti-affinity|node affinity]]

## Check yourself

> [!question]- What must exist before a nodeSelector can work?
> A matching label on the node.

> [!question]- Where does `nodeSelector` go in the pod definition?
> Under `spec`, next to `containers`.

> [!question]- How do you say "any node that is not Small"?
> You can't with a nodeSelector. Use node affinity with `NotIn`.
