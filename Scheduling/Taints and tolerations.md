---
tags:
  - taints
  - tolerations
aliases:
Documentation: https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/
---

## How and where to define it
**spec.tolerations** <[]Tolerations>


## Why we need it
[Affinity]([[Affinity and anti-affinity]]) is a properties of [Pods]([[pod|pods]]) that attracts nodes. Taints do the opposite.

Toleration on **PODS**
Taints on **NODES**

Tolerations allow scheduling, but *does* *not guarantee allocation*.

```bash
kubectl taint nodes node1 key1=value1:<effect>
```

effects are:
* NoSchedule - Do not allow new pods to schedule onto the node unless
    they tolerate the taint, but allow all pods submitted to Kubelet without
    going through the scheduler to start, and allow all already-running pods to
    continue running. Enforced by the scheduler.

* PreferNoSchedule - Like **TaintEffectNoSchedule**, but the scheduler tries
    not to schedule new pods onto the node, rather than prohibiting new pods
    from scheduling onto the node entirely. Enforced by the scheduler.

* NoExecute -  Evict any already-running pods that do not tolerate the taint. Currently enforced by **NodeController**.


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
