---
tags:
  - k8s
  - networking
aliases:
  - LoadBalancer
---
# ⚖️ LoadBalancer Service

- type of [[Services|service]]
- puts the **cloud provider's load balancer** in front of the app

## The problem

- [[NodePort Service|NodePort]] → app reachable on `<any-node-ip>:30008`
	- users want **one URL** (`http://myapp.com`), not node IPs + high ports
- fix by hand: own LB VM (nginx, HAProxy) → forwards to the nodes
	- tedious task: set it up, maintain it, update it when nodes change

## The fix

- on a supported cloud (GCP, AWS, Azure) → use that platform's LB
	- direct integration: k8s creates + configures it for you
- set `type: LoadBalancer` instead of `NodePort`
	- under the hood: LB → NodePort → ClusterIP → pods

```mermaid
flowchart LR
    U[users] --> LB[cloud load balancer]
    LB --> N1["node 1<br/>:30008"]
    LB --> N2["node 2<br/>:30008"]
    N1 --> P[pods]
    N2 --> P
```

## YAML

```yaml
apiVersion: v1
kind: Service
metadata:
  name: myapp-service
spec:
  type: LoadBalancer
  ports:
    - targetPort: 80
      port: 80
      nodePort: 30008
  selector:
    app: myapp
    type: front-end
```

- same as the [[NodePort Service#YAML|NodePort YAML]], only `type` changes

## Commands

```bash
k get svc myapp-service      # EXTERNAL-IP = the LB address (<pending> while it's created)
minikube tunnel              # on minikube: gives LoadBalancer services an external IP
```

- important: on an unsupported environment (VirtualBox, bare metal, minikube without tunnel)
	- no LB gets created, `EXTERNAL-IP` stays `<pending>`
	- behaves like a **NodePort** service

## Check yourself

> [!question]- What does LoadBalancer give you that NodePort doesn't?
> One external address in front of all the nodes, managed by the cloud provider.

> [!question]- What happens with `type: LoadBalancer` on a platform without LB support?
> It works like a NodePort service; the external IP stays `<pending>`.
