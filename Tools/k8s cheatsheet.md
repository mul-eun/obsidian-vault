---
tags:
  - k8s
  - cheatsheet
aliases:
  - kubectl cheatsheet
  - k8s cheat sheet
---
 # k8s cheatsheet

- `k` = `kubectl` (alias in `~/.zshrc`)
- most commands take `-n <ns>` → see [[Namespaces]]
- not sure where a field goes → `k explain <kind>.spec`


**k run --image=image --dry-run=client -o yml > spec.yml**

## My aliases

| Alias                   | Runs                                  |
| ----------------------- | ------------------------------------- |
| `k`                     | `kubectl`                             |
| `kaf` / `kdf`           | `kubectl apply -f` / `delete -f`      |
| `kgp` / `kgpw` / `kgpo` | `get pods` / `-w` (watch) / `-o wide` |
| `kdp`                   | `describe pod`                        |
| `kgn` / `kga`           | `get nodes` / `get all`               |
| `kl`                    | `logs`                                |
| `kex`                   | `exec -it`                            |
| `kns <ns>`              | switch namespace                      |
| `kctx <ctx>`            | switch context (cluster)              |

## Run

```bash
k run nginx --image=nginx                    # pod
k run nginx --image=nginx --namespace=dev    # pod in dev
k run nginx --image=nginx --port=80 --labels="app=myapp,tier=fe"
```

## Generate YAML instead of writing it

- more + exam tips: [[Imperative commands]]

- `--dry-run=client` → creates nothing
- `-o yaml` → prints the YAML → save it, edit it, `k create -f`

```bash
k run nginx --image=nginx --dry-run=client -o yaml > pod.yml
k create deployment nginx --image=nginx --replicas=3 --dry-run=client -o yaml > deploy.yml
k expose deployment nginx --port=80 --type=NodePort --dry-run=client -o yaml > svc.yml
k create namespace dev --dry-run=client -o yaml > ns.yml
```

## Create / change / delete

```bash
k create -f file.yml        # fails if it exists
k apply -f file.yml         # creates or updates
k replace -f file.yml       # updates from the edited file
k edit <kind> <name>        # edit live, does NOT update the file
k delete -f file.yml
k delete <kind> <name>
```

## Look

```bash
k get pods                       # also: rs, deploy, svc, ns, nodes, all
k get pods -o wide               # + IP + node
k get pods -A                    # all namespaces
k get pods --show-labels
k get pods -l app=myapp          # filter by label
k get pods -w                    # watch
k describe pod <name>            # events at the bottom → why it's not running
k get pod <name> -o yaml         # the full live object
```

## Debug

```bash
k logs <pod>
k logs <pod> -c <container>      # pod with several containers
k logs <pod> -f                  # follow
k exec -it <pod> -- sh           # shell in the container
k get events --sort-by=.metadata.creationTimestamp
k explain pod.spec.containers
```

- `describe` → **Events** section first
	- `ImagePullBackOff` → wrong image name / no access
	- `CrashLoopBackOff` → app starts + dies → `k logs <pod> --previous`
	- `Pending` → no node fits (scheduler, resources)

## Scale

- see [[ReplicaSets#Scaling (3 → 6)]]

```bash
k scale --replicas=6 -f replicaset-definition.yml
k scale --replicas=6 replicaset myapp-replicaset
k scale --replicas=6 deployment myapp
```

## Deployments

- see [[Deployments]]

```bash
k create deployment myapp --image=nginx --replicas=3
k set image deployment/myapp nginx=nginx:1.27
k rollout status deployment/myapp
k rollout history deployment/myapp
k rollout undo deployment/myapp
```

## Services

- see [[Services]]

```bash
k expose deployment myapp --port=80 --type=NodePort
k expose pod nginx --port=80 --name=nginx-svc            # ClusterIP
k get svc
k get endpoints <svc>                                    # which pods it points at
k port-forward svc/<svc> 8080:80                         # look at it in the browser
```

- important: to open a UI in the browser → `port-forward`, never `kubectl proxy`

## Namespaces + contexts

```bash
k get ns
k create namespace dev
k config set-context --current --namespace=dev    # or: kns dev
k config get-contexts                             # * = current
k config use-context minikube                     # or: kctx minikube
k config current-context
```

## minikube

```bash
minikube start / stop / status
minikube service <svc> --url     # URL for a NodePort service
minikube tunnel                  # external IP for LoadBalancer services
minikube dashboard
```

- `connection refused localhost:8080` → minikube not running / no context → `minikube start`

## Short names

| Kind | Short |
|---|---|
| pods | `po` |
| replicasets | `rs` |
| replicationcontrollers | `rc` |
| deployments | `deploy` |
| services | `svc` |
| namespaces | `ns` |
| nodes | `no` |
| configmaps | `cm` |

- full list: `k api-resources`
