---
tags:
  - k8s
  - labels
  - selectors
aliases:
  - labels
  - selectors
description: Tag objects with key-value pairs, then find them by those tags
Documentation: https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/
Lab: https://app.kodekloud.com/learn/courses/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/b3ab7207-de2b-4cda-8d36-f8d974eec73d?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# 🏷️ Labels and Selectors

- **label** → key-value pair on an object, in `metadata.labels`
- **selector** → picks the objects that have those labels
- this is how objects find each other: Service → pods, ReplicaSet → pods, pod → node

## YAML

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: webapp
  labels:
    app: webapp             # label of the ReplicaSet itself
spec:
  replicas: 2
  selector:
    matchLabels:
      app: webapp           # which pods it owns
  template:
    metadata:
      labels:
        app: webapp         # label of the pods, must match the selector
    spec:
      containers:
        - name: webapp
          image: nginx:alpine
```

## How it works

| Object | Selector field |
|---|---|
| [[Services\|Service]] | `spec.selector` |
| [[ReplicaSets\|ReplicaSet]], [[Deployments\|Deployment]], [[DaemonSets\|DaemonSet]] | `spec.selector.matchLabels` or `matchExpressions` |
| pod → node | [[Node Selectors\|nodeSelector]], [[Affinity and anti-affinity\|affinity]] |

- several labels in one selector → **all** must match
- **annotations** look similar, but only hold information; you can't select by them

## Commands

```bash
k get pods --show-labels
k get pods -l app=webapp,env!=dev           # , means AND
k get pods -l 'env in (dev,test)'           # also: notin
k get all -l app=webapp --no-headers | wc -l    # count

k label pod <name> env=dev
k label pod <name> env=prod --overwrite
k label pod <name> env-                     # trailing - removes it
```

## Watch out

- template labels don't match the selector → the API rejects the object
- the selector of a Deployment can't be changed after creation
- remove a pod's label → its ReplicaSet lets it go and creates a replacement

## Check yourself

> [!question]- Which two label blocks must match in a ReplicaSet?
> `spec.selector.matchLabels` and `spec.template.metadata.labels`.

> [!question]- How do you list pods that are in `prod` and belong to `webapp`?
> `k get pods -l env=prod,app=webapp`
