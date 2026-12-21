---
tags: [k8s, runtime]
aliases: [containerd, Docker, CRI, crictl]
---
# 🐳 Docker vs containerd

- [[Kubernetes]] doesn't need Docker
- talks to any runtime that implements the **CRI** → containerd is the most common one

## History

- Docker = most dominant tool (because it was first)
- [[Kubernetes]] was built to orchestrate Docker specifically (tightly coupled)
- k8s grew in popularity, other runtimes appeared (e.g. rkt)
	- → k8s introduced **CRI** (Container Runtime Interface)
	- any runtime can plug in
- runtimes follow the **OCI** (Open Container Initiative) specs
	- image spec → how an image should be built
	- runtime spec → how a container should be run
- Docker was not built to support CRI
	- k8s still wanted to support Docker → introduced **dockershim** (translation layer)
	- dockershim removed in **k8s 1.24**
- important: Docker-built images still work
	- they follow the OCI image spec
	- only Docker *the runtime* was dropped, not Docker images

## docker vs dockerd vs containerd

```mermaid
flowchart LR
    CLI["docker (CLI)"] --> D["dockerd (daemon)"] --> C[containerd] --> R["runc (runs the container)"]
    K[kubelet] -- CRI --> C
```

- **docker** → the CLI you type commands into
- **dockerd** → Docker daemon
	- the CLI talks to it
	- handles images, networking, volumes, builds
- **containerd** → runtime underneath dockerd, actually manages containers
	- started inside Docker, now a separate CNCF project
	- supports CRI natively → [[kubelet]] talks to it directly (no Docker, no dockershim)
- **runc** → low-level, creates the container process (OCI runtime spec)

## CLI tools

- `ctr`
	- comes with containerd
	- low-level debugging only
	- not for prod
- `nerdctl`
	- containerd project
	- Docker-like CLI, near drop-in replacement for `docker` commands
	- OK for general use
- `crictl`
	- comes with Kubernetes
	- talks to **any** CRI runtime
	- inspect + debug containers on a node, alongside the [[kubelet]]
	- debugging only
	- knows about pods (`crictl pods`)
- important: don't create containers with crictl
	- the kubelet doesn't know about them → deletes them

```bash
ctr images pull docker.io/library/redis:alpine
ctr run docker.io/library/redis:alpine redis

nerdctl run --name redis redis:alpine
nerdctl run --name webserver -p 80:80 -d nginx

crictl pull busybox
crictl images
crictl ps -a
crictl exec -i -t <container-id> ls
crictl logs <container-id>
crictl pods
```

- practise → [[Lab 1 - nginx on containerd]]

## crictl runtime endpoint

- default: tries these sockets in order
	- containerd → `unix:///run/containerd/containerd.sock`
	- CRI-O → `unix:///run/crio/crio.sock`
	- cri-dockerd → `unix:///var/run/cri-dockerd.sock`
	- (older versions also tried dockershim)
- override with a flag or an env var

```bash
crictl --runtime-endpoint unix:///run/containerd/containerd.sock ps
export CONTAINER_RUNTIME_ENDPOINT=unix:///run/containerd/containerd.sock
```

## Check yourself

> [!question]- What does CRI stand for, and why was it added?
> Container Runtime Interface. It lets Kubernetes work with any runtime, not only Docker.

> [!question]- What was dockershim, and when was it removed?
> A translation layer that let Kubernetes keep using Docker, which doesn't support CRI. Removed in Kubernetes 1.24.

> [!question]- Which CLI would you use to debug containers on a Kubernetes node?
> `crictl`. It works with any CRI runtime and understands pods.
