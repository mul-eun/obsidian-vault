---
tags: [k8s, index]
---
# ☸️ Kubernetes core concepts: start here

> [!abstract] How to use these notes
> Read the notes in the order below. Each one ends with **Check yourself** questions: try to answer, then click to reveal. Tick a box when you're done with a note.

Big picture, with diagrams: [[00 How it all fits together]]

## Learning path

### 01 Architecture

- [ ] 1. [[Kubernetes]]: the big picture, master and worker nodes
- [ ] 2. [[Docker vs containerd]]: what actually runs the containers
- [ ] 3. [[ETCD|etcd]]: where the cluster state lives
- [ ] 4. [[kube-apiserver]]: the front door to the cluster
- [ ] 5. [[kube controller manager]]: keeps the cluster in the desired state
- [ ] 6. [[kube scheduler]]: decides where pods run
- [ ] 7. [[kubelet]]: the captain of each worker node
- [ ] 8. [[kube-proxy]]: networking between services

### 02 Workloads

- [ ] 9. [[pod]]: the smallest thing you deploy
- [ ] 10. [[ReplicaSets]]: keep N copies of a pod running
- [ ] 11. [[Deployments]]: rolling updates + rollbacks on top of ReplicaSets
- [ ] 12. [[Namespaces]]: group and isolate resources, DNS between them

### 03 Services

- [ ] 13. [[Services]]: a stable name + IP in front of pods
	- [[NodePort Service|NodePort]], [[ClusterIP Service|ClusterIP]], [[LoadBalancer Service|LoadBalancer]]

### 04 kubectl

- [ ] 14. [[Imperative vs Declarative]]: steps vs desired state
- [ ] 15. [[Imperative commands]]: exam tips, generate YAML with `--dry-run=client -o yaml`

> [!tip] Keep open while you practise
> [[k8s cheatsheet]] · [[Vim cheatsheet]]

## Labs

- [ ] [[Lab 1 - nginx on containerd]]: run nginx on containerd, then as a pod from your own YAML

## Colour key

The notes use callouts so the important parts stand out:

> [!info] Info
> Definitions and how things work.

> [!tip] Tip
> Commands and shortcuts worth remembering.

> [!warning] Watch out
> Common mistakes and exam traps.

> [!example] Example
> Worked examples and YAML.

> [!question]- Check yourself (click to open)
> Questions at the end of each note, with the answer inside.

## Cheat sheet: where to find a component's options

| Component | kubeadm cluster | Installed manually |
|---|---|---|
| [[kube-apiserver]] | `/etc/kubernetes/manifests/kube-apiserver.yaml` | `/etc/systemd/system/kube-apiserver.service` |
| [[kube controller manager\|controller manager]] | `/etc/kubernetes/manifests/kube-controller-manager.yaml` | `/etc/systemd/system/kube-controller-manager.service` |
| [[kube scheduler\|scheduler]] | `/etc/kubernetes/manifests/kube-scheduler.yaml` | `/etc/systemd/system/kube-scheduler.service` |
| [[ETCD\|etcd]] | `/etc/kubernetes/manifests/etcd.yaml` | `/etc/systemd/system/etcd.service` |
| [[kubelet]] | not deployed by kubeadm, always installed manually | `/etc/systemd/system/kubelet.service` |
| [[kube-proxy]] | DaemonSet in `kube-system` | `/etc/systemd/system/kube-proxy.service` |

On any node, `ps aux | grep <component>` shows the running process with all its options.
