---
tags:
  - lifecycle
Documentation: https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/
Lab:
---
A new rollout creates a new [[ReplicaSets|ReplicaSet]]

When a rolling update is created, it creates a new Revision #

kubectl rollout status deployment/<deployment-name>
kubectl rollout history deployment/<deployment-name>

2 type of strategies:
- RecreateStrategy: Destroy all instances, deploy all new pods (downtime)
- RollingUpdate: We take down old ver, we brign up new ver one by one (no downtime) **(DEFAULT)**


