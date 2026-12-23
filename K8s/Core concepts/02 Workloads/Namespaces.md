---
tags:
  - k8s
  - workloads
aliases:
  - Namespace
  - namespace
  - ns
Documentation: https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
---
# 🏠 Namespaces

- like **family names** → used to group things
	- people in the Smith house call each other by first name
	- outside the house → full name ("John Smith")
	- same in k8s: inside a namespace → short name, from another namespace → full name
- isolate resources: `dev`, `prod`, one per team, ...
- each namespace can get its own: 
	- policies → who can do what
	- resource limits → CPU / memory (see [[#Resource Quota]])

## Created automatically

- `default` → where everything goes if you don't say otherwise
- `kube-system` → k8s' own components ([[kube-proxy]], DNS, ...)
	- keep out of it, so you don't delete / break them by mistake
- `kube-public` → resources readable by all users
- important: `k get pods` only shows the **current** namespace (usually `default`)

## Reaching a service in another namespace

- same namespace → just the name
	- `mysql.connect("db-service")`
- other namespace → full DNS name
	- `mysql.connect("db-service.dev.svc.cluster.local")`
	- `<service>.<namespace>.svc.cluster.local`
		- `svc` → it's a [[Services|service]]
		- `cluster.local` → the cluster's default domain

## Namespace in YAML

- add `namespace:` under `metadata`
	- object always gets created there, no `--namespace` needed

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: myapp-pod
  namespace: dev
  labels:
    app: myapp
    type: front-end
spec:
  containers:
    - name: nginx-container
      image: nginx
```

## Creating a namespace

- (first way) YAML

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: dev
```

```bash
k create -f namespace-dev.yml
```

- (second way) `k create namespace dev`

## Switching namespace

- set it as the default for the current context:

```bash
kubectl config set-context $(kubectl config current-context) --namespace=dev
kubectl config set-context --current --namespace=dev    # shorter, same thing
kns dev                                                 # my alias, see [[k8s cheatsheet]]
```

- after that: `k get pods` → pods in `dev`
	- `default` now needs `-n default`
- check which one you're in: `k config view --minify | grep namespace`

## Resource Quota

- limits the total a namespace can use
- `ResourceQuota` object, created **in** that namespace

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-quota
  namespace: dev
spec:
  hard:
    pods: "10"
    requests.cpu: "4"
    requests.memory: 5Gi
    limits.cpu: "10"
    limits.memory: 10Gi
```

- `requests` → guaranteed minimum, `limits` → maximum
- important: once a CPU / memory quota exists, every pod must set requests / limits
	- or creating it fails

```bash
k create -f compute-quota.yml
k describe resourcequota compute-quota -n dev    # used vs hard
```

## Commands

```bash
k get namespaces                       # or: k get ns
k get pods --namespace=kube-system     # or: -n kube-system
k get pods --all-namespaces            # or: -A
k create -f pod-definition.yml --namespace=dev
k create namespace dev
k delete namespace dev                 # deletes EVERYTHING in it
```

## Check yourself

> [!question]- A pod in `default` wants service `db-service` in `dev`. What name does it use?
> `db-service.dev.svc.cluster.local`

> [!question]- Which 3 namespaces exist from the start?
> `default`, `kube-system`, `kube-public`.

> [!question]- How do you make `dev` your default namespace?
> `kubectl config set-context --current --namespace=dev`

> [!question]- What happens to a pod without requests / limits in a namespace with a CPU quota?
> It's rejected: with a compute quota, pods must set them.
