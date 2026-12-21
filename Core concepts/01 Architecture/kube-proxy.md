---
tags: [k8s, worker-node, networking]
aliases: [kube proxy]
---
# 🔀 kube-proxy

- runs on every [[Kubernetes#Worker nodes|worker node]]
- makes [[Kubernetes#Service communication|services]] reachable across the cluster

## The pod network

- every [[pod]] can reach every pod
- through the **pod network** → virtual network spanning all nodes

```
(Web server pod 10.32.0.14) -> pod network -> (Database pod 10.32.0.15)
```

- important: no guarantee the DB pod keeps the same IP forever
	- recreated → new IP

## Services

- use a **service** instead of the pod's IP
	- stable name + IP
- web server pod looks up service `db` → gets its IP
- service forwards the traffic to the DB pod, wherever it is
- a service is not a real thing
	- not a container, not a process, not on the pod network
	- only exists as rules → that's where kube-proxy comes in
- services find their pods by **labels** (same as [[ReplicaSets#Labels and selectors|ReplicaSets]])
- full notes: [[Services]] → [[NodePort Service|NodePort]], [[ClusterIP Service|ClusterIP]], [[LoadBalancer Service|LoadBalancer]]

## What kube-proxy does

- watches the [[kube-apiserver]] for new services
- for each one → creates **iptables** rules on the node
	- traffic for the service IP → forwarded to the pods behind it

```mermaid
flowchart LR
    WEB((web pod)) -- "db (10.96.0.12)" --> IPT["iptables rule<br/>created by kube-proxy"] --> DB((db pod<br/>10.32.0.15))
```

## Running it

- kubeadm → **DaemonSet** in `kube-system`
	- exactly one kube-proxy pod per node
	- `kubectl get pods -n kube-system`
	- `kubectl get daemonset -n kube-system`
- manual → download the binary, run as a service on each node

## Check yourself

> [!question]- Why not connect to a pod by its IP?
> Pod IPs change when a pod is recreated. A service gives a stable name and IP.

> [!question]- How does kube-proxy forward service traffic?
> It creates iptables rules on every node that send the service's IP to the pods behind it.

> [!question]- How does kubeadm deploy kube-proxy?
> As a DaemonSet, so one runs on every node.
