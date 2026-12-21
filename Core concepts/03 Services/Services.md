---
tags:
  - k8s
  - networking
aliases:
  - Service
  - service
  - svc
---
# 🔌 Services

- a Kubernetes object, just like [[pod|pods]], [[ReplicaSets]] or [[Deployments]]
- gives a **stable name + IP** in front of a group of pods
	- pods die and come back with new IPs → the service stays the same
- enables communication:
	- between pods / groups of pods (FE → BE → DB)
	- from the outside (users, our laptop) → into the app
	- to external data sources
- loosely couples microservices → each layer can scale / move without breaking the others
- important: a service is not a container or a process
	- it only exists as rules on every node → set up by [[kube-proxy#Services|kube-proxy]]

## How a service finds its pods

- by **labels**, same as [[ReplicaSets#Labels and selectors|ReplicaSets]]
- `spec.selector` = the labels from the pod's `metadata.labels`
- every matching pod becomes a backend (endpoint)
	- new pod with the same labels → added automatically

```mermaid
flowchart LR
    U[client] --> S["Service<br/>selector: app=myapp"]
    S --> P1["pod<br/>app=myapp"]
    S --> P2["pod<br/>app=myapp"]
    S --> P3["pod<br/>app=myapp"]
```

## Types

- [[NodePort Service|NodePort]]
	- listens on a port **on every node** → forwards to the pods
	- external access: `http://<node-ip>:30008`
- [[ClusterIP Service|ClusterIP]] (default)
	- virtual IP **inside** the cluster
	- for internal communication (FE → BE, BE → redis)
- [[LoadBalancer Service|LoadBalancer]]
	- provisions the cloud provider's load balancer (AWS / GCP / Azure)
	- one URL in front of all the nodes

| Type | Reachable from | Typical use |
|---|---|---|
| ClusterIP | inside the cluster only | backend, DB, cache |
| NodePort | `<node-ip>:30000-32767` | quick external access, labs |
| LoadBalancer | the cloud LB's address | production external access |

## Commands

```bash
k create -f service-definition.yml
k get services                          # or: k get svc
k describe service myapp-service        # shows Endpoints = the pod IPs
k get endpoints myapp-service
k expose deployment myapp --port=80 --type=NodePort   # create a service without YAML
k delete service myapp-service
```

- to look at a service in the browser → `k port-forward svc/myapp-service 8080:80`
	- not `kubectl proxy`: it puts the page and the API on one origin, with your credentials

## Check yourself

> [!question]- Why not just call the pod's IP?
> Pods are recreated all the time and get a new IP each time. The service gives one stable name + IP.

> [!question]- How does a service know which pods to send traffic to?
> `spec.selector` matches the pods' labels. Every matching pod is an endpoint.

> [!question]- Which type is the default?
> ClusterIP.
