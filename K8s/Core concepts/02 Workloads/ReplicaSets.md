---
tags:
  - k8s
  - workloads
aliases:
  - ReplicaSet
  - replicaset
  - rs
  - Replication Controller
  - ReplicationController
  - rc
---
# 🔁 ReplicaSets

- managed by the replication controller, part of [[kube controller manager#Replication controller|kube-controller-manager]]
- keeps **N copies** of a [[pod]] running

## Why

- HA: run multiple instances of the same pod in the cluster
	- 1 pod dies → a new one is created
	- (similar idea to autoscaling groups in AWS)
- even with 1 pod: if it dies, it gets replaced
- load balancing + scaling
	- spans **multiple nodes** in the cluster
	- more users → more replicas

## Replication Controller vs ReplicaSet

- Replication Controller
	- older technology
	- `apiVersion: v1`
	- selector optional, exact label match only
- ReplicaSet
	- replacement + recommended
	- `apiVersion: apps/v1`
	- **selector required** (major difference)
	- selector can also match by sets (`matchExpressions`)
- both: same idea, same `template` + `replicas`

## YAML

- `metadata` + `spec` twice:
	- once for the ReplicaSet
	- once for the pod, inside `template`
- `template` = the pod definition from [[pod#Pod YAML]], minus `apiVersion` + `kind`
- `replicas` + `selector` go under the **top** `spec`, next to `template`

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: myapp-replicaset
  labels:
    app: myapp
    type: front-end
spec:
  template:
    metadata:
      name: myapp-pod
      labels:
        app: myapp
        type: front-end
    spec:
      containers:
      - name: nginx-container
        image: nginx
  replicas: 3
  selector:
    matchLabels:
      type: front-end
```

- common errors (see [[Vim cheatsheet]] for fixing indentation)
	- `did not find expected key` → indentation broken, check the line above too
	- `unknown field "replicas"` → `replicas` / `selector` not indented under `spec`
	- `unknown field "spec.template.metadata.spec"` → pod `spec` indented under `metadata`, must be same level
- `k explain replicaset.spec` → lists which fields go where

## Labels and selectors

- the ReplicaSet watches pods with matching **labels**
- `selector.matchLabels` must match the labels in `template.metadata.labels`
	- no match → error on create
- can manage pods that were **not** created by the ReplicaSet
	- e.g. 3 pods with `type: front-end` already running → ReplicaSet with `replicas: 3` adopts them, creates nothing new
	- still needs `template`, to create new pods when one dies
- labels = how lots of things find pods (services too, see [[kube-proxy#Services]])

## Scaling (3 → 6)

- (first way) edit the file: `replicas: 6`, then
	- `k replace -f replicaset-definition.yml`
	- (`k create` fails, the ReplicaSet already exists)
- (second way) `k scale --replicas=6 -f replicaset-definition.yml`
	- does **not** update the file
- (third way) `k scale --replicas=6 replicaset myapp-replicaset`
	- type + name
	- does **not** update the file

## Commands

```bash
k create -f replicaset-definition.yml
k get replicaset                         # or: k get rs
k get pods                               # myapp-replicaset-xxxxx
k describe replicaset myapp-replicaset
k delete replicaset myapp-replicaset     # also deletes its pods
k replace -f replicaset-definition.yml
k scale --replicas=6 -f replicaset-definition.yml
k explain replicaset.spec
k edit replicaset myapp-replicaset       # edit live, does not update the file
```

## Check yourself

> [!question]- Main difference between Replication Controller and ReplicaSet?
> ReplicaSet requires `selector` (and supports set-based matching). ReplicaSet = `apps/v1`, Replication Controller = `v1`.

> [!question]- Does `k scale` update your YAML file?
> No. Only editing the file + `k replace -f` keeps the file in sync.

> [!question]- Why does a ReplicaSet need `template` if it can adopt existing pods?
> To create new pods when one dies or when you scale up.
