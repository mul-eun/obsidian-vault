---
tags:
  - k8s
  - scheduling
  - taints
  - tolerations
aliases:
  - taints
  - tolerations
description: Keep pods off a node unless they tolerate its taint
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/
Lab: https://app.kodekloud.com/learn/courses/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/5f131c63-820e-4c1b-9c0b-9cc4ea81e22a?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# 🛡️ Taints and tolerations

- **taint** on a **node** → keeps pods away
- **toleration** on a **pod** → lets it ignore that taint
- like bug spray: node = person, taint = spray, pod = bug; only a tolerant bug can land

## YAML

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: blue-app
spec:
  containers:
    - name: blue-app
      image: nginx:alpine
  tolerations:              # matches the taint app=blue:NoSchedule
    - key: app
      operator: Equal
      value: blue
      effect: NoSchedule
```

## How it works

| Effect | New pods without the toleration | Pods already running without it |
|---|---|---|
| `NoSchedule` | not placed here | stay |
| `PreferNoSchedule` | avoided if possible | stay |
| `NoExecute` | not placed here | **evicted** |

| `operator` | Matches |
|---|---|
| `Equal` (default) | same key **and** value |
| `Exists` | same key, any value → leave `value` out |

- no `effect` in the toleration → matches every effect
- `tolerationSeconds` with `NoExecute` → how long the pod may stay before it is evicted

## Commands

```bash
k taint node node01 app=blue:NoSchedule
k taint node node01 app=blue:NoSchedule-        # trailing - removes it
k describe node node01 | grep -A3 Taints
```

## Watch out

> [!warning] A toleration is permission, not a destination
> The pod **may** go to the tainted node, but can also land on any other. To send it there, add [[Affinity and anti-affinity|affinity]].

- this is why your pods don't run on the control plane: kubeadm taints it with `node-role.kubernetes.io/control-plane:NoSchedule`

## Check yourself

> [!question]- Where does the taint go, and where the toleration?
> Taint on the node, toleration on the pod.

> [!question]- Which effect also removes pods that are already running?
> `NoExecute`.

> [!question]- node01 has a taint and your pod tolerates it. Will it run on node01?
> Maybe. It is allowed there, but the scheduler can pick another node.
