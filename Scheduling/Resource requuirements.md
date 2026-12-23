---
tags:
Documentation:
Lab:
---

spec.resources
requests.memory: 1Gi
cpu: 2
limits. memory: 2Gi
cpu: 4

If it need more, it is throttled, with CPU, but not with memory... it can use more mem than its limit, and it will be termianted (OOM Error)


Behavior CPU 
* with any limit set, one pod can consume all CPU resources, any other POD would have trouble being assigned to node
* no req, limits yes: we assume req = limit 
* req set, limit set: ideal, issue is if pod1 needs more CPU and pod2 is not using much CPU, we do not want to limit POD 1 of CPU as long as POD 2 does not need it
* req set, limit not: any pod can consume as many CPU as available, if POD 2 requires additional CPU, it will be guaranteed its req CPU cycle (the most ideal setup)

Behavior memory:
* no req, no limit: POD1 can consume all mem, prevents POD2 of using memory
* no req, spec limit: req = limit 
* set req, set limit
* set req, no limit: any pod can cosnume as much mem as availalbe, POD1 needs more memory? It could kill POD2 and free up memory
LimitRange exists

Resource Quotas
