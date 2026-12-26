---
tags:
  - k8s
  - lifecycle
aliases:
  - rollout
  - rollback
description: How a Deployment replaces its pods, and how to go back
Documentation: https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/
Lab: https://uklabs.kodekloud.com/topic/practice-test-rolling-updates-and-rollbacks-2/
---
# 🔄 Rolling updates & rollbacks

- change the pod template of a [[Deployments|Deployment]] → a **rollout** starts → new revision
- each revision is its own [[ReplicaSets|ReplicaSet]]; the old ones stay at 0 pods, ready for a rollback

## YAML

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: webapp
spec:
  replicas: 4
  selector:
    matchLabels:
      app: webapp
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1           # extra pods allowed (default 25%)
      maxUnavailable: 0     # pods that may be missing (default 25%)
  template:
    metadata:
      labels:
        app: webapp
    spec:
      containers:
        - name: webapp
          image: nginx:1.28-alpine
```

## How it works

| `strategy.type` | What happens | Downtime |
|---|---|---|
| `RollingUpdate` (default) | new pods come up as old ones go down | no |
| `Recreate` | all old pods stop, then the new ones start | yes |

```mermaid
flowchart LR
    D[Deployment] --> R1["ReplicaSet, revision 1<br/>4 → 0 pods"]
    D --> R2["ReplicaSet, revision 2<br/>0 → 4 pods"]
```

- rollback → the old ReplicaSet is scaled up again and gets a **new** revision number
- `Recreate` is for apps that can't run two versions at the same time

## Commands

```bash
k set image deploy/webapp webapp=nginx:1.29-alpine      # container=image
k rollout status deploy/webapp
k rollout history deploy/webapp
k rollout history deploy/webapp --revision=2            # what was in it
k rollout undo deploy/webapp                            # previous revision
k rollout undo deploy/webapp --to-revision=1
k rollout restart deploy/webapp                         # same spec, new pods
```

## Watch out

- "no downtime" needs a `readinessProbe`, otherwise a pod counts as ready as soon as it starts
- scaling does **not** create a revision, only template changes do
- only the last 10 revisions are kept (`revisionHistoryLimit`)
- broken image → the rollout gets stuck and doesn't undo itself; run `k rollout undo`

## Check yourself

> [!question]- What happens to the old ReplicaSet after an update?
> It stays with 0 pods, so you can roll back to it.

> [!question]- Which strategy has downtime?
> `Recreate`.

> [!question]- You are on revision 3 and run `k rollout undo`. Which revision are you on?
> Revision 4, with the content of revision 2.
