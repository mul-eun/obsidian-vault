---
tags:
  - k8s
  - lifecycle
aliases:
  - multi-container pod
  - sidecar
  - init container
description: Several containers in one pod, and which one starts first
Documentation: https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/
Lab: https://uklabs.kodekloud.com/topic/practice-test-multi-container-pods-2/
---
https://kubernetes.io/docs/concepts/workloads/pods/init-containers/
https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/

# 👥 Multi Container Pods

- several containers in one [[pod]]: same node, created and deleted together
- **shared:** the network (same IP, they talk over `localhost`) and any volume that each of them mounts
- **not shared:** the image, the filesystem, env vars
- use it for a helper that is useless without the app; separate apps go in separate pods

## How it works

| Pattern | Field | Starts | Runs | Example |
|---|---|---|---|---|
| **Co-located** | `containers` | no guaranteed order | as long as the pod | two processes that need each other |
| **Init** | `initContainers` | before the app, one by one | until it finishes | wait for the DB, run a migration |
| **Sidecar** | `initContainers` + `restartPolicy: Always` | before the app | as long as the pod | log shipper, proxy, scanner |

- co-located vs sidecar: only the sidecar has a **start order**, and it stops **after** the app
- `initContainers` run from top to bottom: each init must succeed, each sidecar only has to start

```mermaid
flowchart LR
  init["init: wait-for-db"] -->|finished| side["sidecar: log-shipper"]
  side -->|started| app["app: nginx"]
```

## YAML

`containers` and `initContainers` are lists, so each extra container is one more `-` item.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app
spec:
  initContainers:
    - name: wait-for-db               # init: must finish first
      image: busybox:1.36
      command: ["sh", "-c", "until nc -z -w 2 db 5432; do echo waiting; sleep 2; done"]
    - name: log-shipper               # sidecar: keeps running
      image: busybox:1.36
      restartPolicy: Always           # this line makes it a sidecar
      command: ["sh", "-c", "tail -F /logs/access.log"]
      volumeMounts:
        - name: logs
          mountPath: /logs
  containers:
    - name: app
      image: nginx:alpine
      volumeMounts:
        - name: logs
          mountPath: /var/log/nginx   # same volume, different path
  volumes:
    - name: logs
      emptyDir: {}                    # deleted together with the pod
```

- in real life the sidecar is Filebeat: app → log file → **Filebeat** → Elasticsearch → Kibana → you

## Commands

```bash
k get pod app                                # READY counts app + sidecars, not init containers
k describe pod app                           # state of each container
k logs app -c log-shipper                    # one container, init containers too
k logs app --all-containers --prefix         # all of them, with their names
k exec -it app -c app -- sh                  # shell in one container
```

## Watch out

> [!warning] A stuck init container blocks the app
> The pod stays in `Init:0/2` and the app never starts. Read its logs: `k logs app -c wait-for-db`.

- `Init:Error` or `Init:CrashLoopBackOff` → the init container fails and is retried
- two containers can't listen on the same port, because they share one IP
- you can't add a container to a running pod → delete and recreate it, or change the Deployment
- without `restartPolicy: Always`, a log shipper in `initContainers` never finishes → the app never starts
- sidecars in `initContainers` are on by default from Kubernetes **1.29**

## Check yourself

> [!question]- The DB must answer before the app starts. Which pattern?
> An init container. It finishes only when the DB answers, and the app waits for it.

> [!question]- Co-located or sidecar for a log shipper?
> Sidecar. It starts before the app and stops after it, so it is there for the startup and shutdown logs too.

> [!question]- How do two containers in a pod share files?
> A volume, for example `emptyDir`, mounted in both. The path can be different in each.

See also: [[pod]] · [[Commands and Arguments in K8s]] · [[Configuring Applications]]
