---
tags:
  - k8s
  - index
aliases:
  - map
  - big picture
description: How every note connects, from kubectl to a running pod
---
# How it all fits together

> [!abstract] One sentence
> You describe the state you want in YAML, the [[kube-apiserver]] stores it in [[ETCD|etcd]], controllers and the [[kube scheduler|scheduler]] work out which pods go where, and the [[kubelet]] on each node makes it real, while [[Services]] give those pods a stable address.

Read the notes in the order of [[00 Start here]]. Come back here when you need the big picture.

## The big picture

```mermaid
flowchart TB
    YOU["you<br/>kubectl"]

    subgraph CP["control plane"]
        API["kube-apiserver<br/>the only door"]
        ETCD[("etcd<br/>cluster state")]
        CM["controller manager<br/>ReplicaSet · Deployment · DaemonSet"]
        SCH["kube-scheduler<br/>picks a node"]
    end

    subgraph NODE["worker node"]
        KL["kubelet<br/>the captain"]
        RT["container runtime<br/>containerd"]
        PODS(("pods"))
        KP["kube-proxy"]
        MAN["/etc/kubernetes/manifests<br/>static pods"]
    end

    SVC["Service<br/>ClusterIP · NodePort · LoadBalancer"]
    USERS["users / other pods"]

    YOU -->|"imperative or declarative YAML"| API
    API <--> ETCD
    CM <-->|"watch, create pods"| API
    SCH <-->|"bind pod to node"| API
    API <-->|"pod specs + status"| KL
    KL --> RT --> PODS
    MAN -.->|"no scheduler, no API needed"| KL
    API --> KP
    KP -.->|"programs the rules for"| SVC
    USERS --> SVC
    SVC -->|"label selector"| PODS
```

## The layers

### 1. You and kubectl

- [[Imperative vs Declarative]] → you either give steps (`k run`, `k create`) or describe the end state (`k apply -f`)
- [[Imperative commands]] → generate YAML fast with `--dry-run=client -o yaml`
- everything you send goes to the [[kube-apiserver]]; nothing talks to the nodes directly
- tools: [[k8s cheatsheet]] · [[Vim cheatsheet]]

### 2. Control plane: stores and decides

| component | job | in one line |
| --- | --- | --- |
| [[kube-apiserver]] | front door | every component, and you, talk only to it |
| [[ETCD\|etcd]] | memory | the desired + current state of the cluster |
| [[kube controller manager]] | keeps promises | sees "3 replicas wanted, 2 running" → creates one |
| [[kube scheduler]] | placement | chooses a node for each new pod, starts nothing |

### 3. Worker nodes: make it real

- [[kubelet]] → watches the API for pods bound to its node, asks the runtime to run them, reports back
- [[Docker vs containerd|container runtime]] → pulls images, runs the containers
- [[kube-proxy]] → turns Services into network rules on every node
- [[Static Pods]] → the kubelet also runs pods from files in `/etc/kubernetes/manifests`, without the scheduler
	- this is how kubeadm runs the control plane itself

### 4. Workloads: what you actually create

```mermaid
flowchart LR
    D["Deployment<br/>rollouts + rollbacks"] --> RS["ReplicaSet<br/>keep N copies"] --> P1(("pod")) & P2(("pod")) & P3(("pod"))
    DS["DaemonSet<br/>one per node"] --> N1(("pod on node01")) & N2(("pod on node02"))
    SP["static pod file"] --> K["kubelet"] --> SP1(("pod"))
```

- [[pod]] → the smallest unit; containers always live in one
- [[ReplicaSets]] → keep N copies of a pod alive
- [[Deployments]] → manage ReplicaSets, so you get rolling updates and rollbacks
- [[DaemonSets]] → exactly one copy on every (selected) node: log collectors, monitoring agents, storage
- [[Static Pods]] → made by the kubelet alone, not by a controller
- [[Namespaces]] → group all of the above; each one can get its own quota (see [[Resource requirements]])

### 5. Scheduling: which node gets the pod

Every rule in `Scheduling/` is an input to one decision: **which node does this pod go on?**

```mermaid
flowchart TD
    P["new pod"] --> NN{"spec.nodeName set?"}
    NN -->|"yes: manual scheduling"| KL["kubelet on that node runs it"]
    NN -->|no| S["scheduler from spec.schedulerName<br/>default-scheduler unless set"]
    S --> F["filter: drop nodes that fail a check<br/>requests fit · taints tolerated · nodeSelector / required affinity match"]
    F -->|"some nodes left"| R["score the rest<br/>preferred affinity · free resources"]
    R --> B["bind pod to the best node"] --> KL
    F -->|"no node left"| PR{"higher priority than running pods?"}
    PR -->|yes| EV["preempt: evict lower-priority pods"] --> F
    PR -->|no| PEN["Pending"]
```

| note | question it answers | set on |
| --- | --- | --- |
| [[Basics\|Manual scheduling]] | can I skip the scheduler? → `spec.nodeName` | pod |
| [[Resource requirements]] | does the node have room? | pod (requests / limits) |
| [[Taints and tolerations]] | is this pod **allowed** on the node? | node (taint) + pod (toleration) |
| [[Node Selectors]] | does the node have this exact label? | node (label) + pod |
| [[Affinity and anti-affinity]] | same, but with In / NotIn / Exists and "preferred" | node (label) + pod |
| [[Priority]] | who wins when the cluster is full? | PriorityClass + pod |
| [[Custom Schedulers]] | who makes the decision at all? | scheduler config + `spec.schedulerName` |

> [!tip] Taints push, affinity pulls
> - taints keep **other** pods off a node
> - affinity / nodeSelector send **this** pod to a node
> - to dedicate a node to one app you need **both**

### 6. Services: how traffic reaches pods

- [[Services]] → stable name + IP in front of pods that keep dying and changing IP
- [[ClusterIP Service|ClusterIP]] → inside the cluster only (default)
- [[NodePort Service|NodePort]] → a port on every node
- [[LoadBalancer Service|LoadBalancer]] → the cloud provider's load balancer on top of NodePort
- across namespaces → `<service>.<namespace>.svc.cluster.local` (see [[Namespaces]])

## The glue: labels

Almost every connection between objects is a **label** match. If something "can't find" its pods or its nodes, check the labels first.

| who selects | what | where it's set | note |
| --- | --- | --- | --- |
| ReplicaSet / Deployment | its pods | `spec.selector.matchLabels` | [[ReplicaSets#Labels and selectors\|ReplicaSets]] |
| Service | its backend pods | `spec.selector` | [[Services#How a service finds its pods\|Services]] |
| pod | a node | `spec.nodeSelector` / `spec.affinity` | [[Node Selectors]] · [[Affinity and anti-affinity]] |
| you | anything | `k get pods -l app=web` | [[Labels and Selectors]] |

> [!warning] Taints are not labels
> A taint is its own field on the node (`k taint nodes ...`). nodeSelector and affinity can't see it, and tolerations can't see labels.

## Life of a pod, end to end

```mermaid
sequenceDiagram
    participant You as you (kubectl)
    participant API as kube-apiserver
    participant E as etcd
    participant C as controller manager
    participant S as scheduler
    participant K as kubelet
    participant R as containerd
    You->>API: k apply -f deployment.yaml
    API->>E: store Deployment
    C->>API: Deployment → ReplicaSet → 3 pods, no node yet
    S->>API: pod 1 → node01 (filter + score)
    K->>API: any pods for node01?
    K->>R: pull image, start containers
    K->>API: pod Running
    API->>E: store status
```

## Still to flesh out

- [[Basics]] → manual scheduling, no frontmatter or structure yet
- [[DaemonSets]], [[Static Pods]], [[Priority]], [[Custom Schedulers]] → short drafts
- [[Labels and Selectors]], [[Taints and tolerations]] → partly structured

## Check yourself

> [!question]- You run `k apply -f deployment.yaml`. Which components touch it before a container starts?
> kubectl → [[kube-apiserver]] → [[ETCD|etcd]] → [[kube controller manager|controller manager]] creates the ReplicaSet and pods → [[kube scheduler|scheduler]] binds each pod to a node → [[kubelet]] → container runtime.

> [!question]- Which two kinds of pods are not placed by the default scheduler?
> Pods with `spec.nodeName` set (manual scheduling) and [[Static Pods]]. Pods with a different `spec.schedulerName` are placed by that [[Custom Schedulers|custom scheduler]] instead.

> [!question]- A Service has no endpoints. What do you check first?
> That `spec.selector` matches the labels on the pods.

> [!question]- You want only the GPU app on the GPU node. Taint, affinity or both?
> Both. The taint keeps other pods off; affinity makes sure the GPU app goes there.
