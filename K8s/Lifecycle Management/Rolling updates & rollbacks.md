---
tags:
  - lifecycle
Documentation: https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/
Lab: https://uklabs.kodekloud.com/topic/practice-test-rolling-updates-and-rollbacks-2/
---
A new rollout creates a new [[ReplicaSets|ReplicaSet]]

When a rolling update is created, it creates a new Revision #

kubectl rollout status deployment/<deployment-name>
kubectl rollout history deployment/<deployment-name>

2 type of strategies:
- RecreateStrategy: Destroy all instances, deploy all new pods (downtime)
- RollingUpdate: We take down old ver, we brign up new ver one by one (no downtime) **(DEFAULT)**


Rollback:
- kubectl rollout undo deployment <deployment-name>

