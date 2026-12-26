---
tags: [k8s, workloads]
aliases: [pods, Pod]
---
# 📦 Pod

- smallest unit we can create in [[Kubernetes]]
- containers always run inside a pod

## Where pods live

- cluster has nodes → node has pods
- simplest: 1 cluster, 1 node, 1 pod

```mermaid
flowchart TB
    subgraph Cluster
        subgraph N1[Node 1]
            P1((pod))
            P2((pod))
        end
        subgraph N2[Node 2]
            P3((pod))
        end
    end
```

## Scaling

- users increase → create a **new pod** (not a new container in the same pod)
	- a [[ReplicaSets|ReplicaSet]] does this for you
- no more capacity on the node → deploy a **new node** in the cluster, with new pods
- important: scale pods, not containers

## Pods and containers

- usually 1 pod = 1 container (1:1)
- a pod **can** have many containers
	- not the same container though
	- extras = helpers (**[[Multi Container Pods|sidecars]]**), e.g. a log shipper next to a web server
- containers in the same pod
	- share the network → reach each other on `localhost`
	- share storage
	- created + deleted together

## Pod YAML

- 4 root-level properties, all **required**
	- `apiVersion` → version of the k8s API used to create the object
	- `kind` → Pod, ReplicaSet, Deployment, Service
	- `metadata` → dictionary: `name`, `labels`
	- `spec` → what's inside, e.g. `containers`
- apiVersion depends on the kind
	- Pod → `v1`
	- Service → `v1`
	- ReplicaSet → `apps/v1`
	- Deployment → `apps/v1`

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: myapp-pod
  labels:            # any key-value pairs you like
    app: myapp
    type: front-end
spec:
  containers:        # a list: a pod can have several containers
    - name: nginx-container
      image: nginx
```

- important: indentation matters
	- `labels` under `metadata`
	- `containers` is a **list** → each container starts with `-`
- `nginx-container` = a **container** in the pod `myapp-pod`
	- a pod has many containers, not the other way round

## Commands

```bash
kubectl run nginx --image=nginx           # quick pod, no YAML
kubectl create -f pod-definition.yaml     # from a file
kubectl apply -f pod-definition.yaml      # create or update
kubectl get pods
kubectl get pods -o wide                  # also shows node and IP
kubectl describe pod myapp-pod
kubectl delete pod myapp-pod

# generate YAML without creating anything
kubectl run nginx --image=nginx --dry-run=client -o yaml > pod.yaml
```

- practise → [[Lab 1 - nginx on containerd]]

## Check yourself

> [!question]- Your app gets more users. Do you add a container to the pod or add a pod?
> Add a pod. Extra containers in a pod are only for helpers, not copies of the app.

> [!question]- What are the four required top-level properties of a Kubernetes YAML?
> `apiVersion`, `kind`, `metadata` and `spec`.

> [!question]- What apiVersion does a Deployment use?
> `apps/v1`

> [!question]- How do containers in the same pod talk to each other?
> Over `localhost`, because they share the network.
