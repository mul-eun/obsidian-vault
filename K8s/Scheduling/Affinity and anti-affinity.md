---
aliases:
  - node affinity
  - nodeAffinity
  - anti-affinity
tags:
  - k8s
  - scheduling
  - affinity
  - anti-affinity
description: Place pods on nodes with expressions (In, NotIn, Exists), required or preferred
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#affinity-and-anti-affinity
Lab: https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/82f88613-8cc6-458d-8e29-e55154890fc7?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# Affinity and anti-affinity

## Why we need it

- [[Node Selectors]] only do an **exact label match**
- can't express things like
	- place on a **Large OR Medium** node
	- place on any node that is **NOT Small**
- node affinity → same goal (pod on particular nodes), but with **expressions**

## How and where to define it

- **node** → labeled beforehand, same as for node selectors (see [[Labels and Selectors]])
- **pod** → `spec.affinity.nodeAffinity`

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
              - key: size
                operator: In
                values:
                  - Large
                  - Medium
```

### Operators

| Operator | Means | Example |
|---|---|---|
| `In` | label value is one of the list | `size` in `Large`, `Medium` |
| `NotIn` | label value is none of the list | `size` not in `Small` |
| `Exists` | label key is present, any value | node has a `size` label |

- `Exists` takes **no `values`**

```yaml
- key: size
  operator: NotIn
  values:
    - Small
```

```yaml
- key: size
  operator: Exists
```

### Types

- name = what happens **during scheduling** + what happens **during execution**
	- **DuringScheduling** → the pod does not exist yet, it is being created for the first time
	- **DuringExecution** → the pod is already running and something changes in the environment
		- e.g. an admin removes the label from the node

| Type | During scheduling | During execution |
|---|---|---|
| `requiredDuringSchedulingIgnoredDuringExecution` | **required**: no matching node → pod is not scheduled | ignored: pod keeps running |
| `preferredDuringSchedulingIgnoredDuringExecution` | **preferred**: tries a matching node, else places it anywhere | ignored: pod keeps running |
| `requiredDuringSchedulingRequiredDuringExecution` *(planned)* | required | **required**: pod is evicted if the label goes away |

> [!tip] Reading the names
> Split them in two: `required|preferred` **DuringScheduling** + `Ignored|Required` **DuringExecution**.

## Limitations

> [!warning] Affinity attracts, it does not repel
> - affinity makes **this** pod go to the chosen nodes
> - it does **not** stop **other** pods from landing on those nodes
> - to reserve nodes for certain pods → combine with [[Taints and tolerations]]

- long and verbose compared to a node selector
	- for a single exact match, a [[Node Selectors|nodeSelector]] is simpler

## Check yourself

> [!question]- How do you place a pod on any node that is NOT Small?
> Node affinity with `operator: NotIn` and `values: [Small]`.

> [!question]- What does "IgnoredDuringExecution" mean?
> Once the pod is running, later label changes on the node don't affect it.

> [!question]- Required vs preferred during scheduling: what happens if no node matches?
> Required: the pod is not scheduled (stays Pending). Preferred: it is placed on any available node.

> [!question]- Does node affinity keep other pods off a node?
> No. Combine it with [[Taints and tolerations]] for that.
