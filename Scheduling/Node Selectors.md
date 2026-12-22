---
tags: [k8s, scheduling]
aliases: [nodeSelector, node selector]
description: Pin pods to nodes with matching labels
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#nodeselector
Lab:
---
# Node Selectors

## Why we need it

- default setup → **any [[pod]] can go to any node**
- nodes are not all equal, e.g. one has more CPU + memory
	- a heavy pod should run on the big node, not wherever there's room
- node selector → limit a pod to run on **particular nodes**

## How and where to define it

- matches on node **labels** (see [[Labels and Selectors]])
- two places:
	- **node** → gets the label, beforehand
	- **pod** → asks for it in `spec.nodeSelector`

1. **on the node**: add the label

```bash
k label nodes <node-name> <label-key>=<label-value>
k label nodes node01 size=Large
```

2. **in the pod**: add `spec.nodeSelector`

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
    size: Large   # label on the node
```

3. the [[kube scheduler|scheduler]] only places the pod on nodes with `size=Large`

```mermaid
flowchart LR
    P["pod<br/>nodeSelector: size=Large"] --> L["node01<br/>size=Large"]
    P -. "no match" .-> M["node02<br/>size=Medium"]
    P -. "no match" .-> S["node03<br/>size=Small"]
```

> [!tip] Check the labels
> `k get nodes --show-labels` · `k describe node <node-name>`

## Limitations

> [!warning] Exact match only
> - can't express complex requirements, e.g.
> 	- place on a **Large OR Medium** node
> 	- place on any node that is **NOT Small**
> - for that → [[Affinity and anti-affinity|node affinity]]

## Check yourself

> [!question]- What must exist before a nodeSelector can work?
> A matching label on the node: `k label nodes <node-name> <key>=<value>`.

> [!question]- Where does `nodeSelector` go in the pod definition?
> Under `spec`, next to `containers`.

> [!question]- How do you say "any node that is not Small"?
> You can't with a nodeSelector. Use [[Affinity and anti-affinity|node affinity]] with the `NotIn` operator.
