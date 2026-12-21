---
tags:
  - k8s
  - networking
aliases:
  - NodePort
---
# 🚪 NodePort Service

- type of [[Services|service]]
- listens on a port **on the node** → forwards to the pods
- external access: `http://<node-ip>:<nodePort>`

## The 3 ports

- named from the **service's** point of view
- `targetPort`
	- port on the [[pod]], where the app listens (e.g. `80`)
	- not set → same as `port`
- `port`
	- port on the service itself
	- **the only required one**
- `nodePort`
	- port on the node, reachable from outside
	- range **30000 - 32767**
	- not set → a free one from the range is picked

```mermaid
flowchart LR
    U["user<br/>192.168.1.2:30008"] -->|nodePort 30008| N[node]
    N --> S["service<br/>port 80"]
    S -->|targetPort 80| P["pod<br/>10.244.0.2:80"]
```

## YAML

```yaml
apiVersion: v1
kind: Service
metadata:
  name: myapp-service
spec:
  type: NodePort
  ports:
    - targetPort: 80
      port: 80
      nodePort: 30008
  selector:
    app: myapp
    type: front-end
```

- `ports` is a **list** → one service can map several ports
- `selector` = labels from the pod's `metadata.labels`
	- links the service to the pods (see [[ReplicaSets#Labels and selectors]])

## Many pods, many nodes

- many pods with matching labels → all become endpoints
	- load balancing algorithm: **random**
	- session affinity: yes
- pods spread over several nodes
	- the service spans **all nodes** in the cluster automatically
	- same `nodePort` on every node → `<any-node-ip>:30008` works
- 1 pod on 1 node, n pods on 1 node, n pods on n nodes
	- service is created **exactly the same**, no extra steps
	- new pods → added automatically

## Commands

```bash
k create -f service-definition.yml
k get svc                                 # PORT(S): 80:30008/TCP
curl http://<node-ip>:30008
minikube service myapp-service --url      # on minikube: prints the URL to use
```

## Check yourself

> [!question]- `port`, `targetPort`, `nodePort`: which is which?
> `targetPort` = pod, `port` = service, `nodePort` = node (30000-32767). Named from the service's point of view.

> [!question]- Which port is required?
> Only `port`. `targetPort` defaults to `port`, `nodePort` gets a free one from the range.

> [!question]- Pods on 3 nodes: which node IP do you use?
> Any of them. The service spans all nodes, with the same `nodePort` everywhere.
