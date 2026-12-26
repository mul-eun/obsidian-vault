---
tags:
  - k8s
  - scheduling
aliases:
  - scheduler plugins
  - extension points
description: Change how the scheduler decides, by turning plugins on and off
Documentation: https://kubernetes.io/docs/reference/scheduling/config/
Lab:
---
# 🎛️ Scheduler Profiles

- the [[kube scheduler|scheduler]] is a chain of **plugins**
- a **profile** = a scheduler name + which plugins are on or off
- several profiles in **one** process → no second scheduler to run (compare [[Custom Schedulers]])

## YAML

```yaml
apiVersion: kubescheduler.config.k8s.io/v1
kind: KubeSchedulerConfiguration
profiles:
  - schedulerName: default-scheduler
  - schedulerName: no-scoring       # used with spec.schedulerName in the pod
    plugins:
      preScore:
        disabled:
          - name: "*"               # all plugins at this point
      score:
        disabled:
          - name: "*"
```

## How it works

| Phase | What it does | Main plugins | Extension points |
|---|---|---|---|
| **Queue** | sorts waiting pods | `PrioritySort` | `queueSort` |
| **Filter** | drops nodes that can't run the pod | `NodeResourcesFit`, `NodeName`, `NodeUnschedulable`, `TaintToleration`, `NodeAffinity`, `NodePorts` | `preFilter`, `filter`, `postFilter` |
| **Score** | ranks the nodes that are left | `NodeResourcesFit`, `ImageLocality`, `TaintToleration`, `NodeAffinity` | `preScore`, `score`, `reserve` |
| **Bind** | assigns the pod to the best node | `DefaultBinder` | `permit`, `preBind`, `bind`, `postBind` |

- **extension point** = a place in the chain where a plugin can hook in; one plugin can use several
- `ImageLocality` → prefers nodes that already have the image
- [[Priority|preemption]] happens in `postFilter`, when no node is left
- `multiPoint` → turn a plugin on or off at all its points at once
- own plugins → written in Go and compiled into your own scheduler

## Commands

```bash
# on a kubeadm control plane: add --config=<file> to the scheduler's static pod
vi /etc/kubernetes/manifests/kube-scheduler.yaml
k logs -n kube-system -l component=kube-scheduler
```

## Watch out

- the config file must also be mounted into the scheduler pod (`hostPath` volume)
- all profiles must use the same `queueSort` plugin, because there is only one queue

## Check yourself

> [!question]- How do you change the default behaviour of the scheduler?
> In a `KubeSchedulerConfiguration`: enable or disable plugins per extension point, then start the scheduler with `--config`.

> [!question]- Why profiles instead of a second scheduler?
> One process to run, and no two schedulers giving away the same free space.

> [!question]- In which phase does a taint remove a node?
> Filter, by `TaintToleration`.
