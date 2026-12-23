---
tags:
  - taints
  - tolerations
aliases:
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/
Lab: https://app.kodekloud.com/learn/courses/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/5f131c63-820e-4c1b-9c0b-9cc4ea81e22a?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---

## How and where to define it
**spec.tolerations** <[]Tolerations>

```yaml
tolerations:
- key: "key1"
  operator: "Equal"
  value: "value1"
  effect: "NoSchedule"
  
OR

tolerations:
- key: "key1"
  operator: "Exists"
  effect: "NoSchedule"
```

## Why we need it
[Affinity]([[Affinity and anti-affinity]]) is a properties of [Pods]([[pod|pods]]) that attracts nodes. Taints do the opposite.

Toleration on **PODS**
Taints on **NODES**

Tolerations allow scheduling, but *does* *not guarantee allocation*.

```bash
kubectl taint nodes node1 key1=value1:<effect>
```
(Add ' - ' at the end to remvoe the taint)

effects are:
* NoSchedule - Do not allow new pods to schedule onto the node unless
    they tolerate the taint, but allow all pods submitted to Kubelet without
    going through the scheduler to start, and allow all already-running pods to
    continue running. Enforced by the scheduler.

* PreferNoSchedule - Like **TaintEffectNoSchedule**, but the scheduler tries
    not to schedule new pods onto the node, rather than prohibiting new pods
    from scheduling onto the node entirely. Enforced by the scheduler.

* NoExecute -  Evict any already-running pods that do not tolerate the taint. Currently enforced by **NodeController**.




### Need cleanup under this

Taint is like a bug spray, we spray ourselves to get rid of a bug. But there are some bugs that are tolerant and can approach.

Person = node
Bugs = pods

We set restrictions on what pods can be scheduled on a node. See: [[kube scheduler|scheduler]]

By default the scheduler has no restriction on where to place pods, so it places anywhere to spread them out evenly. 

e.g. node1 has taint blue
if not specified, no pods can be placed on a pod with a tain (toleration has to be specified)

we allow pod D to be tolerant to taint blue (add toleration)

D is not placed on node1 by the scheduler

kubectl taint nodes node-name key=value:taint-effect 
(Taint effect: noSchedule, PreferNoSchedule, NoExecute)

spec.tolerations