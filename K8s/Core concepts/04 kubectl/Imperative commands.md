---
tags:
  - k8s
  - kubectl
  - exam
aliases:
  - imperative commands
  - certification tips
  - dry-run
---
# ⚡ Imperative commands (exam tips)

- day to day → mostly **declarative** (YAML files, see [[Imperative vs Declarative]])
- imperative commands are still useful for:
	- one-time tasks → done quickly
	- **generating a YAML template** → edit it instead of writing from scratch
- important: saves a lot of time in the exam
- reference: https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands

## The two flags

- `--dry-run=client`
	- by default the resource is **created** as soon as the command runs
	- with it → nothing is created
	- tells you if the command is right + if the resource can be created
- `-o yaml`
	- prints the resource definition as YAML on screen
- together → generate a file, modify it, then create it

```bash
k run nginx --image=nginx --dry-run=client -o yaml > pod.yaml
vim pod.yaml          # change what you need
k create -f pod.yaml
```

## Pod

- see [[pod]]

```bash
k run nginx --image=nginx                                  # create
k run nginx --image=nginx --dry-run=client -o yaml         # YAML only
```

## Deployment

- see [[Deployments]]

```bash
k create deployment nginx --image=nginx                                  # create
k create deployment nginx --image=nginx --dry-run=client -o yaml         # YAML only
k create deployment nginx --image=nginx --replicas=4                     # with 4 replicas
k scale deployment nginx --replicas=4                                    # scale an existing one
```

- (other way) save the YAML, edit `replicas` or any other field, then create

```bash
k create deployment nginx --image=nginx --dry-run=client -o yaml > nginx-deployment.yaml
```

## Service

- see [[Services]]
- two commands, each with a catch:

| Command | Selector | nodePort |
|---|---|---|
| `k expose` | ✅ uses the pod's **labels** | ❌ can't set it |
| `k create service` | ❌ assumes `app=<name>` | ✅ `--node-port` |

- important: recommended → `k expose`
	- need a nodePort → generate the file with `expose`, add `nodePort` by hand, then create

### ClusterIP

- task: service `redis-service`, type [[ClusterIP Service|ClusterIP]], exposes pod `redis` on port 6379

```bash
k expose pod redis --port=6379 --name redis-service --dry-run=client -o yaml
```

- uses the pod's labels as selectors automatically

```bash
k create service clusterip redis --tcp=6379:6379 --dry-run=client -o yaml
```

- does **not** use the pod's labels
	- assumes selector `app=redis`
	- can't pass selectors as an option
	- pod has other labels → generate the file + fix `selector` before creating

### NodePort

- task: service `nginx-service`, type [[NodePort Service|NodePort]], exposes pod `nginx` port 80 on node port 30080

```bash
k expose pod nginx --type=NodePort --port=80 --name=nginx-service --dry-run=client -o yaml > svc.yaml
# add  nodePort: 30080  under ports, then:
k create -f svc.yaml
```

- uses the pod's labels, but **can't** set the node port → add it in the file

```bash
k create service nodeport nginx --tcp=80:80 --node-port=30080 --dry-run=client -o yaml
```

- sets the node port, but does **not** use the pod's labels

## Check yourself

> [!question]- What does `--dry-run=client` do?
> Checks the command and whether the resource can be created, without creating anything.

> [!question]- Fastest way to get a Deployment YAML to edit?
> `k create deployment nginx --image=nginx --dry-run=client -o yaml > deploy.yaml`

> [!question]- You need a NodePort service for a pod with custom labels on port 30080. Which command?
> `k expose pod ... --type=NodePort --dry-run=client -o yaml > svc.yaml`, add `nodePort: 30080` by hand, then `k create -f svc.yaml`. `expose` gets the selector right; `create service` would assume `app=<name>`.
