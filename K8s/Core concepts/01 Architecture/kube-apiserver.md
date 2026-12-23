---
tags: [k8s, control-plane]
aliases: [kube-api, API server, apiserver]
---
# 🚪 kube-apiserver

- primary management component of [[Kubernetes]]
- every request to the cluster goes through it

## What it does

- `kubectl` goes through the kube-apiserver
- `kubectl` is not necessary → can call the API directly

```bash
curl -X POST /api/v1/namespaces/default/pods ...
# Pod created!
```

- important: the **only** component that talks directly to [[ETCD|etcd]]
	- [[kube scheduler|scheduler]], [[kube controller manager|controller manager]], [[kubelet]] etc. → all go through the kube-apiserver

## What happens on a request

- read (e.g. `kubectl get pods`)
	1. authenticate user
	2. validate request
	3. retrieve data from etcd
- create a [[pod]] → continues
	4. update etcd (pod exists, no node yet)
	5. [[kube scheduler|scheduler]] sees a pod without a node → picks one → tells the kube-apiserver
	6. kube-apiserver updates etcd → passes the pod to the [[kubelet]] on that node
	7. kubelet → container runtime creates the pod → reports back
	8. kube-apiserver updates etcd with the pod status

```mermaid
sequenceDiagram
    participant U as kubectl
    participant A as kube-apiserver
    participant E as etcd
    participant S as kube-scheduler
    participant K as kubelet
    U->>A: create pod
    A->>A: authenticate + validate
    A->>E: store pod (no node yet)
    S->>A: watch: pod without a node
    S->>A: bind pod to node01
    A->>E: update pod
    A->>K: run this pod
    K->>A: pod running
    A->>E: update status
```

## Running it

- available as a binary → configure + run as a service on the master node
- lots of parameters → https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- important ones
	- `--etcd-servers` → where the [[ETCD|etcd]] servers are (e.g. `https://127.0.0.1:2379`)
	- `--etcd-cafile`, `--etcd-certfile`, `--etcd-keyfile` → connect to etcd over HTTPS
	- `--client-ca-file` → certificate authority for client certificates
	- `--tls-cert-file`, `--tls-private-key-file` → its own HTTPS certificate + key
	- `--kubelet-client-certificate`, `--kubelet-client-key` → connect to the [[kubelet]]s
- most options = certificates → every component connects over HTTPS (security notes)

## Viewing the options

- kubeadm → runs as a pod
	- `kubectl get pods -n kube-system`
	- `/etc/kubernetes/manifests/kube-apiserver.yaml`
- installed as a service
	- `/etc/systemd/system/kube-apiserver.service`
- running process
	- `ps aux | grep kube-apiserver`

## Check yourself

> [!question]- Do you need kubectl to talk to the cluster?
> No. kubectl is a client for the API. You can call the API directly, for example with `curl`.

> [!question]- What are the first three steps of every request?
> Authenticate the user, validate the request, then retrieve or update the data in etcd.

> [!question]- Which option tells the kube-apiserver where etcd is?
> `--etcd-servers`
