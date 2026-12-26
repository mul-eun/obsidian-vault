---
tags:
  - k8s
  - scheduling
aliases:
  - Manual scheduling
  - nodeName
description: Put a pod on a node yourself, without the scheduler
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#nodename
Lab: https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/4a3385a4-be8f-4860-a62a-f228f9fb6dfe?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# 📌 Manual scheduling

- every [[pod]] has a `spec.nodeName`, empty by default
- the [[kube scheduler|scheduler]] looks for pods without one, picks a node and fills it in
- fill it in yourself → the scheduler **skips** the pod

## YAML

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  nodeName: node02
  containers:
    - name: nginx
      image: nginx:alpine
```

## How it works

| `nodeName` | Scheduler running? | Result |
|---|---|---|
| empty | yes | scheduler picks a node |
| empty | no | pod stays `Pending` |
| set | doesn't matter | the [[kubelet]] on that node runs it |

## Commands

```bash
k get pods -o wide                              # NODE column
k get pods -n kube-system | grep scheduler      # is the scheduler running?
k replace --force -f pod.yaml                   # move a pod: delete + recreate
```

## Watch out

- only at **creation time**: you can't change `nodeName` on an existing pod
- the scheduler's checks are skipped: `NoSchedule` [[Taints and tolerations|taints]] don't stop the pod
- not enough room on the node → the pod fails with `OutOfcpu` or `OutOfmemory`
- the node doesn't exist → the pod never runs

> [!tip] For real use
> Prefer [[Node Selectors]] or [[Affinity and anti-affinity]]. They still let the scheduler check the node.

## Check yourself

> [!question]- A pod is `Pending` and `k describe pod` shows no events. What do you check?
> Whether the scheduler is running in `kube-system`.

> [!question]- How do you move a running pod to another node?
> You can't. Change `nodeName` in the YAML and run `k replace --force -f`.
