---
tags: [k8s, control-plane]
aliases: [kube-controller-manager, controller manager, controllers]
---
# 🏢 kube-controller-manager

- manages the **controllers** in [[Kubernetes]]
- master node = ship → controller manager = the office in the master ship

## What a controller is

- a loop
	1. **watch** the cluster (through the [[kube-apiserver]])
	2. **compare** with the desired state
	3. **act** to fix any difference
- all controllers packaged into one process → kube-controller-manager

```mermaid
flowchart LR
    W[Watch the cluster] --> C{Matches the desired state?}
    C -- yes --> W
    C -- no --> F[Fix it] --> W
```

## Node controller

- monitors the nodes
- takes the necessary actions to keep the apps running
- timings
	- checks every node every **5 s** (`--node-monitor-period`)
	- waits **40 s** before marking a silent node **unreachable** (`--node-monitor-grace-period`)
	- after **5 min** → removes the [[pod|pods]] from that node, provisions them on healthy ones (if part of a replica set) (`--pod-eviction-timeout`)
- newer versions: `--pod-eviction-timeout` no longer used
	- the 5 min come from taints on the node now
	- same behaviour

## Replication controller

- monitors the status of replica sets
- makes sure the desired number of pods is available
- pod dies? → creates another one
- more → [[ReplicaSets]]

## Other controllers

- all in the same process
	- Deployment
	- Namespace
	- Endpoint
	- Job + CronJob
	- Service account
	- PV binder + PV protection
	- ...and more
- `--controllers` → which ones run
	- default `*` = all
	- e.g. `--controllers=*,-tokencleaner`

## Viewing the options

- kubeadm
	- `kubectl get pods -n kube-system`
	- `/etc/kubernetes/manifests/kube-controller-manager.yaml`
- installed as a service
	- `/etc/systemd/system/kube-controller-manager.service`
- running process
	- `ps aux | grep kube-controller-manager`

## Check yourself

> [!question]- How long before a silent node is marked unreachable?
> 40 seconds (`--node-monitor-grace-period`).

> [!question]- What happens to pods on a node that stays unreachable for 5 minutes?
> They're removed from that node and recreated on healthy nodes, if they belong to a replica set.

> [!question]- Is each controller a separate process?
> No. They all run inside one process, the kube-controller-manager.
