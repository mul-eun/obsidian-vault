---
tags:
  - k8s
  - scheduling
  - notRTFM
aliases:
  - multiple schedulers
  - schedulerName
description: Run a second scheduler and choose it per pod
Documentation: https://kubernetes.io/docs/tasks/extend-kubernetes/configure-multiple-schedulers/
Lab: https://uklabs.kodekloud.com/topic/practice-test-multiple-schedulers-2/
---
# 🧠 Custom Schedulers

- a cluster can run several schedulers next to the default [[kube scheduler]]
- each has its own **name**, and a [[pod]] picks one with `spec.schedulerName`

## YAML

Scheduler config file, passed with `kube-scheduler --config=<file>`:

```yaml
apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration
profiles:
  - schedulerName: my-scheduler
leaderElection:
  leaderElect: false        # true only with several copies of it
```

Pod that uses it:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  schedulerName: my-scheduler
  containers:
    - name: nginx
      image: nginx:alpine
```

## How it works

- the scheduler usually runs as a pod or Deployment in `kube-system`, with the config from a [[ConfigMaps|ConfigMap]]
- it needs a ServiceAccount with the `system:kube-scheduler` role
- `leaderElect: true` → of several copies only one works, the others wait
	- give it its own `resourceName`, so it doesn't compete with the default scheduler

## Commands

```bash
k get events -o wide | grep Scheduled       # SOURCE = which scheduler placed it
k logs <scheduler-pod> -n kube-system
k get pod <name> -o jsonpath='{.spec.schedulerName}'
```

## Watch out

- wrong name, or that scheduler isn't running → pod stays `Pending` without events
- only different rules, not different code → use [[Scheduler Profiles]] instead of a second scheduler

## Check yourself

> [!question]- Which scheduler does a pod use if you don't set `schedulerName`?
> `default-scheduler`.

> [!question]- When do you need `leaderElect: true`?
> When several copies of the same scheduler run, so only one is active.
