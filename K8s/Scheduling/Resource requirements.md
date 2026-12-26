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
# ⚖️ Resource requirements

- set per container, in `spec.containers[].resources`
- **request** → guaranteed minimum; the [[kube scheduler|scheduler]] uses it to pick a node
- **limit** → maximum it may use while running
- without them, one [[pod]] can eat the whole node

## YAML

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
          cpu: 500m
          memory: 256Mi
        limits:
          cpu: "1"
          memory: 512Mi
```

- **CPU**: `1` = 1 core = `1000m`, smallest is `1m`
- **memory**: `Ki`, `Mi`, `Gi` = powers of 1024; `K`, `M`, `G` = powers of 1000

## How it works

| Goes over the limit | What happens | Why |
|---|---|---|
| CPU | **throttled**, never killed | CPU time can be taken back |
| memory | killed: `OOMKilled` | memory can't be taken back |

| Request | Limit | Result |
|---|---|---|
| no | no | no protection, one pod can starve the others |
| no | yes | request = limit |
| yes | yes | guaranteed, but can't use what others leave idle |
| yes | no | guaranteed, and can use spare capacity |

- **CPU** → request without limit is usually the best setup
- **memory** → set a limit too; a pod far over its request is the first to be killed when the node runs out

### Rules for a whole namespace

| Object | Applies to | Sets |
|---|---|---|
| `LimitRange` | each container | defaults, min and max |
| `ResourceQuota` | all pods of the [[Namespaces\|namespace]] together | total |

```yaml
apiVersion: v1
kind: LimitRange
metadata:
  name: cpu-limits
spec:
  limits:
    - type: Container
      defaultRequest:
        cpu: 250m
      default:              # default limit
        cpu: 500m
      min:
        cpu: 100m
      max:
        cpu: "1"
```

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: team-quota
spec:
  hard:
    requests.cpu: "4"
    requests.memory: 4Gi
    limits.cpu: "10"
    limits.memory: 10Gi
```

## Commands

```bash
k describe node <name>                  # Allocatable, Allocated resources
k describe quota,limits -n <namespace>
k set resources deploy/<name> --requests=cpu=250m --limits=memory=512Mi

# running pod, Kubernetes 1.35+: change CPU and memory in place
k edit pod <name> --subresource resize

# older clusters, or any other locked field: recreate the pod
k get pod <name> -o yaml > pod.yaml     # then edit it
k replace --force -f pod.yaml
```

## Watch out

- the scheduler counts **requests**, not real use
	- too high → nodes look full while idle
	- too low → too many pods on one node
- no node has room → pod stays `Pending` with `Insufficient cpu` or `Insufficient memory`
- a `LimitRange` only affects pods created **after** it
- a plain `k edit pod` can only change the image, `activeDeadlineSeconds`, and add tolerations
- Deployment → edit it directly, it replaces its pods for you ([[Rolling updates & rollbacks]])

## Check yourself

> [!question]- Which value does the scheduler use, the request or the limit?
> The request. The limit is only enforced while the container runs.

> [!question]- What happens over the CPU limit? And over the memory limit?
> CPU: throttled. Memory: killed with `OOMKilled`.

> [!question]- Only a limit is set. What is the request?
> The same as the limit.

> [!question]- How do you give every new pod in a namespace a default CPU limit?
> With a `LimitRange` in that namespace.

See also: [[Cluster Components|k top: real use]]
