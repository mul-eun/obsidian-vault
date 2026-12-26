---
tags:
  - k8s
  - monitoring
aliases:
  - logs
  - k logs
description: Read what a container prints
Documentation: https://kubernetes.io/docs/concepts/cluster-administration/logging/
Lab: https://uklabs.kodekloud.com/topic/practice-test-managing-application-logs-2/
---
# 📜 Application Logs

- `k logs` shows what a container writes to **stdout and stderr**
- an app that logs to a file inside the container shows nothing here

## How it works

- the container runtime writes the output to `/var/log/pods/` on the node
- `k logs` → [[kube-apiserver]] → [[kubelet]] on that node → the file
- the kubelet rotates it: 10 MiB per file, 5 files per container by default

## Commands

```bash
k logs -f <pod>                         # follow live
k logs <pod> -c <container>             # pod with several containers
k logs <pod> --all-containers
k logs <pod> --previous                 # the container before the last restart
k logs <pod> --tail=50 --since=10m --timestamps
k logs -l app=webapp --prefix           # all pods with this label
k logs deploy/<name>                    # one pod of the Deployment
```

## Watch out

- pod deleted → its logs are gone; to keep them, ship them out with a log collector ([[DaemonSets|DaemonSet]])
- with `-l` you get only the last 10 lines per container → add `--tail=-1` for all
- container never started → no logs; look at the Events in `k describe pod <pod>`

## Check yourself

> [!question]- A pod is in `CrashLoopBackOff`. How do you see why it crashed?
> `k logs <pod> --previous`

> [!question]- How do you read one container of a pod that has two?
> `k logs <pod> -c <container>`

See also: [[Cluster Components]]
