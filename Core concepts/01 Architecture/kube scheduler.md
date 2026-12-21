---
tags: [k8s, control-plane]
aliases: [kube-scheduler, scheduler]
---
# 🧭 kube-scheduler

- decides **which node each [[pod]] runs on**
- works through the [[kube-apiserver]]
- important: it **only decides**
	- does not start anything
	- the [[kubelet]] on the chosen node creates the pod

## Why

- nodes have different CPU + memory
- pods need different amounts
- scheduler finds the best fit
	- like deciding which ship each container goes on (container size vs free space)

## How it picks a node

- e.g. pod needs **10 CPU**, nodes have 4, 4, 12, 16
	1. **filter** → drop nodes that can't fit it
		- both 4-CPU nodes out
	2. **rank** → score the rest
		- 12-CPU node → 2 left after placing the pod
		- 16-CPU node → 6 left
		- **16-CPU node wins** (most resources left)

```mermaid
flowchart LR
    A["All nodes"] --> F["Filter: can it fit?"] --> R["Rank: most resources left"] --> N["Chosen node"]
```

- more rules come later (own notes)
	- resource requests + limits
	- taints + tolerations
	- node selectors
	- node affinity

## Running it

- kubeadm → pod in `kube-system`
	- `/etc/kubernetes/manifests/kube-scheduler.yaml`
- manual → download the binary, run as a service (`--config`)
- running process
	- `ps aux | grep kube-scheduler`

## Check yourself

> [!question]- Who places the pod on the node: the scheduler or the kubelet?
> The [[kubelet]]. The scheduler only decides which node.

> [!question]- What are the two phases of scheduling?
> Filter the nodes that can't fit the pod, then rank the rest.

> [!question]- Which node wins the ranking?
> The node with the most resources left after the pod is placed.
