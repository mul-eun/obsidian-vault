---
tags: [k8s, overview]
aliases: [k8s, K8s]
---
# ☸️ Kubernetes

- runs containers across a group of machines (a **cluster**)
- keeps them in the state you asked for

## The ship analogy

- worker nodes = cargo ships (carry the containers)
- master node = control ship (plans, monitors, gives orders, carries no cargo)
- each cargo ship has a captain = [[kubelet]]
	- takes orders from the control ship
	- reports back

## Architecture

- cluster = **master node** (control plane) + **worker nodes**
- worker nodes run [[pod|pods]] → pods run containers ([[Docker vs containerd|Docker or containerd]])
- "master node" = "control plane node" in newer docs (same thing)

```mermaid
flowchart LR
    subgraph M["Master node (control plane)"]
        API[kube-apiserver]
        ETCD[(etcd)]
        SCH[kube-scheduler]
        CM[controller-manager]
        SCH --> API
        CM --> API
        API --> ETCD
    end
    subgraph W1["Worker node"]
        K1[kubelet]
        P1[kube-proxy]
        R1[container runtime]
        POD1((pods))
        K1 --> R1 --> POD1
    end
    API <--> K1
    API <--> P1
```

### Master node (control plane)

- [[kube-apiserver]]
	- most important part
	- every other component talks through it
- [[ETCD|etcd]]
	- key-value store
	- holds the cluster state
- [[kube scheduler|kube-scheduler]]
	- decides which node each pod runs on
- [[kube controller manager|controller-manager]]
	- runs the controllers
	- [[kube controller manager#Node controller|node controller]]
	- [[kube controller manager#Replication controller|replication controller]]

### Worker nodes

- [[kubelet]]
	- the node's agent (captain)
	- takes instructions from the kube-apiserver, reports back
- [[kube-proxy]]
	- networking, so services can reach pods
- container runtime
	- actually runs the containers, e.g. [[Docker vs containerd#docker vs dockerd vs containerd|containerd]]
	- debug with [[Docker vs containerd#CLI tools|crictl]]
- important: in kubeadm the control plane components also run as pods
	- → master node also needs a container runtime + kubelet

## Kubelet is the captain

- node = ship, [[kubelet]] = captain
- captain listens for instructions from the [[kube-apiserver]]
- kube-apiserver regularly fetches status reports from the kubelets → monitors the nodes

## Service communication

- [[kube-proxy]] lets pods on different nodes reach each other through services

```
(Node with web server pods) <---> kube-proxy / service <---> (Node with database pods)
```

## Check yourself

> [!question]- Which component is the only one that talks to etcd?
> The [[kube-apiserver]]. Every other component goes through it.

> [!question]- Which components run on a worker node?
> The [[kubelet]], [[kube-proxy]] and a container runtime.

> [!question]- Does the scheduler start the pod?
> No. The [[kube scheduler|scheduler]] only picks the node. The [[kubelet]] on that node creates the pod.
