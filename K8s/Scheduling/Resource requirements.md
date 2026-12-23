---
tags:
  - k8s
  - scheduling
  - notRTFM
aliases:
  - resources
  - requests and limits
  - resource limits
description: CPU and memory requests and limits per container
Documentation: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
Lab: https://uklabs.kodekloud.com/topic/practice-test-resource-limits-2/
---
# Resource requirements

## Why we need it

- every node has a fixed amount of **CPU + memory**
- the [[kube scheduler|scheduler]] places a [[pod]] on a node with enough free resources
	- no node has enough → pod stays `Pending` (`Insufficient cpu` / `Insufficient memory` in events)
- without limits, **one pod can eat the whole node** and starve the others
- two knobs, per container:
	- **request** → the guaranteed minimum; the scheduler uses it to pick a node
	- **limit** → the maximum it may use at runtime

## How and where to define it

- in the pod, per container: `spec.containers[].resources`

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: webapp
spec:
  containers:
    - name: webapp
      image: webapp
      resources:
        requests:
          memory: "1Gi"
          cpu: 2
        limits:
          memory: "2Gi"
          cpu: 4
```

- units:
	- **CPU** → `1` = 1 vCPU / core; `0.1` = `100m` (milli); smallest is `1m`
	- **memory** → `Gi`, `Mi`, `Ki` (powers of 2) vs `G`, `M`, `K` (powers of 10); `1Gi` ≈ `1.074G`

### Going over the limit

| resource | over the limit | why |
| --- | --- | --- |
| CPU | **throttled**, never killed | CPU time can be taken away |
| memory | can go over briefly, then **terminated** (`OOMKilled`) | memory can't be taken back without killing |

### CPU: the 4 combinations

| requests | limits | behavior |
| --- | --- | --- |
| no | no | one pod can take all CPU, the others get starved |
| no | yes | request = limit (set automatically) |
| yes | yes | guaranteed request, but capped: pod1 can't use CPU that pod2 leaves idle |
| yes | no | guaranteed request, can use any spare CPU → **usually the best setup** |

### Memory: the 4 combinations

| requests | limits | behavior |
| --- | --- | --- |
| no | no | one pod can take all memory, the others can't get any |
| no | yes | request = limit (set automatically) |
| yes | yes | guaranteed request, capped at the limit |
| yes | no | can use any free memory, but if pod2 needs its request, **pod1 gets killed** (memory can't be throttled) |

### Defaults and caps per namespace

- **LimitRange** → default + min/max requests and limits per container in a [[Namespaces|namespace]]
	- applies only to pods created **after** it exists, not to running ones
- **ResourceQuota** → total requests and limits for **all** pods in a namespace

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: cpu-resource-constraint
spec:
  limits:
    - type: Container
      default:          # limit
        cpu: 500m
      defaultRequest:   # request
        cpu: 500m
      max:
        cpu: "1"
      min:
        cpu: 100m
```

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: my-resource-quota
spec:
  hard:
    requests.cpu: 4
    requests.memory: 4Gi
    limits.cpu: 10
    limits.memory: 10Gi
```

> [!tip] See what a node has left
> `k describe node <node-name>` → `Allocatable` and `Allocated resources`

## Limitations

> [!warning] Requests are a reservation, not a measurement
> - the scheduler counts **requests**, not real usage
> 	- requests too high → nodes look full while sitting idle
> 	- requests too low → too many pods packed on a node, fighting for resources
> - no request + no limit → no protection at all, unless a LimitRange sets defaults

> [!warning] You can't change resources on a running pod
> - only these fields of an existing pod can be edited:
> 	- `spec.containers[*].image`
> 	- `spec.initContainers[*].image`
> 	- `spec.activeDeadlineSeconds`
> 	- `spec.tolerations`
> - resources, env vars, service accounts → **delete and recreate** the pod (see below)

### Editing a pod

**Option 1:** `k edit`, then recreate from the saved copy

1. `k edit pod <pod-name>` → change the fields, save
2. the save is denied, but a copy is saved to `/tmp/kubectl-edit-xxxxx.yaml`

![](https://img-c.udemycdn.com/redactor/raw/2019-05-30_14-46-21-89ea56fea6b993ee0ccff1625b13341e.PNG)

![](https://img-c.udemycdn.com/redactor/raw/2019-05-30_14-47-14-07b2638d1a72cb2d5b000c00971f6436.PNG)

3. delete the pod and recreate it from that copy:

```bash
k delete pod webapp
k create -f /tmp/kubectl-edit-ccvrq.yaml
```

**Option 2:** export, edit, recreate

```bash
k get pod webapp -o yaml > my-new-pod.yaml
vi my-new-pod.yaml
k delete pod webapp
k create -f my-new-pod.yaml
```

> [!tip] One step
> `k replace --force -f <file>.yaml` → deletes and recreates in one command

### Editing a deployment

- any field of the pod template can be edited:

```bash
k edit deployment my-deployment
```

- the deployment then deletes the old pods and creates new ones with the change

## Check yourself

> [!question]- Which value does the scheduler use to pick a node, the request or the limit?
> The request. The limit is only enforced at runtime.

> [!question]- What happens when a container goes over its CPU limit? And its memory limit?
> CPU: it gets throttled. Memory: it gets terminated with `OOMKilled`.

> [!question]- Only a limit is set, no request. What is the request?
> The same as the limit.

> [!question]- How do you give every new pod in a namespace a default CPU limit?
> A `LimitRange` in that namespace. It doesn't apply to pods that already exist.

> [!question]- How do you change the memory limit of a running pod?
> You can't edit it in place. Get the YAML (`k edit` copy or `-o yaml`), then delete and recreate, or use `k replace --force -f`.
