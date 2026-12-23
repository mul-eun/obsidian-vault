---
tags:
  - k8s
  - networking
aliases:
  - ClusterIP
---
# 🧩 ClusterIP Service

- type of [[Services|service]], the **default** one
- virtual IP **inside** the cluster → not reachable from outside
- for communication between layers: front-end → back-end → redis / DB

## The problem

- pods get IPs, but the IPs are **not static**
	- pods go down and get recreated all the time → new IP
- FE pod → BE pod: which IP should it call?
	- 3 BE pods → which one?

## The fix

- ClusterIP groups the pods behind **one name + one IP**
	- FE calls `back-end` (the service name) → service picks a BE pod
- each layer can scale / move without breaking the communication between services
- easy + effective way to run microservices on k8s

```mermaid
flowchart LR
    F1[front-end pod] --> B["back-end<br/>ClusterIP service"]
    F2[front-end pod] --> B
    B --> P1[back-end pod]
    B --> P2[back-end pod]
    B --> P3[back-end pod]
```

## YAML

```yaml
apiVersion: v1
kind: Service
metadata:
  name: back-end
spec:
  type: ClusterIP
  ports:
    - targetPort: 80
      port: 80
  selector:
    app: myapp
    type: back-end
```

- `type: ClusterIP` can be left out → it's the default
- `targetPort` = pod port, `port` = service port (same as [[NodePort Service#The 3 ports]])
- no `nodePort` → nothing opened on the nodes
- `selector` = labels of the back-end pods

## Commands

```bash
k create -f clusterip-service.yml
k get svc back-end                  # CLUSTER-IP column, EXTERNAL-IP <none>
k describe svc back-end             # Endpoints = back-end pod IPs
```

- other pods reach it by name: `http://back-end` (or `back-end.<namespace>.svc.cluster.local`)

## Check yourself

> [!question]- Why does the front-end call the service and not a back-end pod?
> Pod IPs change and there are several pods. The service gives one stable name + IP and spreads the traffic.

> [!question]- What happens if you leave out `type`?
> You get a ClusterIP service.

> [!question]- Can you reach a ClusterIP service from your laptop?
> Not directly: it only exists inside the cluster. Use `k port-forward svc/back-end 8080:80` to look at it.
