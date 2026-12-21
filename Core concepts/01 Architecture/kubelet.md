---
tags: [k8s, worker-node]
aliases: [kubelets]
---
# ⚓ kubelet

- the **captain** of each worker node
- takes orders from the [[kube-apiserver]], runs the [[pod|pods]], reports back

## What it does

1. **registers** the node with the cluster
2. **creates pods**
	- [[kube scheduler|scheduler]] → kube-apiserver → kubelet
	- kubelet asks the [[Docker vs containerd|container runtime]] to pull the image + run the containers
3. **monitors** the node + its pods
4. **reports** status of the node + pods back to the kube-apiserver (regularly)

```mermaid
flowchart LR
    S[kube-scheduler] --> A[kube-apiserver] --> K[kubelet] --> R["container runtime (containerd)"] --> P((pod))
    K -. status reports .-> A
```

## Installing it

- important: kubeadm does **not** deploy kubelets
	- unlike the other components
	- always install manually on every node
	- download the binary → run as a service

## Viewing the options

- running process + options
	- `ps aux | grep kubelet`
- config file (path shown in `--config`)
	- `/var/lib/kubelet/config.yaml`
- service status + logs
	- `systemctl status kubelet`
	- `journalctl -u kubelet`

## Check yourself

> [!question]- Does kubeadm install the kubelet?
> No. You install it manually on every node.

> [!question]- Who does the kubelet take instructions from?
> The [[kube-apiserver]].

> [!question]- What does the kubelet use to actually run the containers?
> The container runtime, for example containerd, through the CRI.
