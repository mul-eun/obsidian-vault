# k8s-notes

![Kubernetes](https://img.shields.io/badge/kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Obsidian](https://img.shields.io/badge/obsidian-7C3AED?style=flat-square&logo=obsidian&logoColor=white)
![Markdown](https://img.shields.io/badge/format-markdown-000000?style=flat-square&logo=markdown&logoColor=white)
![Target](https://img.shields.io/badge/target-CKA-326CE5?style=flat-square)
![Status](https://img.shields.io/badge/status-in__progress-orange?style=flat-square)

```console
$ kubectl explain notes
KIND:     Vault
VERSION:  obsidian/v1

DESCRIPTION:
     Study notes for the Certified Kubernetes Administrator (CKA) exam.
     One concept per note: how it works, the YAML, the kubectl commands,
     and a "Check yourself" quiz at the end.

ENTRYPOINT:
     Core concepts/00 Start here.md
```

Plain Markdown, written in [Obsidian](https://obsidian.md). Readable on GitHub; best in Obsidian, where `[[wikilinks]]`, collapsible callouts and the graph view work.

> [!TIP]
> Start at [`00 Start here`](Core%20concepts/00%20Start%20here.md): the full learning path, in order, with checkboxes.

<!-- AUTO-INDEX:START -->

## Learning path

```mermaid
flowchart LR
    N0["Architecture"]
    N1["Workloads"]
    N2["Services"]
    N3["kubectl"]
    N4["Scheduling"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
```

## Layout

```console
$ tree --dirsfirst -P '*.md' --prune
.
├── Core concepts/
│   ├── 01 Architecture/
│   │   ├── Docker vs containerd.md
│   │   ├── ETCD.md
│   │   ├── kube controller manager.md
│   │   ├── kube scheduler.md
│   │   ├── kube-apiserver.md
│   │   ├── kube-proxy.md
│   │   ├── kubelet.md
│   │   └── Kubernetes.md
│   ├── 02 Workloads/
│   │   ├── Deployments.md
│   │   ├── Namespaces.md
│   │   ├── pod.md
│   │   └── ReplicaSets.md
│   ├── 03 Services/
│   │   ├── ClusterIP Service.md
│   │   ├── LoadBalancer Service.md
│   │   ├── NodePort Service.md
│   │   └── Services.md
│   ├── 04 kubectl/
│   │   ├── Imperative commands.md
│   │   └── Imperative vs Declarative.md
│   └── 00 Start here.md
├── Scheduling/
│   ├── Affinity and anti-affinity.md
│   ├── Basics.md
│   ├── DaemonSets.md
│   ├── Labels and Selectors.md
│   ├── Node Selectors.md
│   ├── Resource requirements.md
│   ├── Static Pods.md
│   └── Taints and tolerations.md
└── Tools/
    ├── k8s cheatsheet.md
    └── Vim cheatsheet.md

7 directories, 29 files
```

## Index

### 01 · Architecture

`Core concepts/01 Architecture/`

| # | Note | Summary |
|--:|---|---|
| 1 | [Kubernetes](Core%20concepts/01%20Architecture/Kubernetes.md) | The big picture, master and worker nodes |
| 2 | [Docker vs containerd](Core%20concepts/01%20Architecture/Docker%20vs%20containerd.md) | What actually runs the containers |
| 3 | [etcd](Core%20concepts/01%20Architecture/ETCD.md) | Where the cluster state lives |
| 4 | [kube-apiserver](Core%20concepts/01%20Architecture/kube-apiserver.md) | The front door to the cluster |
| 5 | [kube-controller-manager](Core%20concepts/01%20Architecture/kube%20controller%20manager.md) | Keeps the cluster in the desired state |
| 6 | [kube-scheduler](Core%20concepts/01%20Architecture/kube%20scheduler.md) | Decides where pods run |
| 7 | [kubelet](Core%20concepts/01%20Architecture/kubelet.md) | The captain of each worker node |
| 8 | [kube-proxy](Core%20concepts/01%20Architecture/kube-proxy.md) | Networking between services |

### 02 · Workloads

`Core concepts/02 Workloads/`

| # | Note | Summary |
|--:|---|---|
| 9 | [Pod](Core%20concepts/02%20Workloads/pod.md) | The smallest thing you deploy |
| 10 | [ReplicaSets](Core%20concepts/02%20Workloads/ReplicaSets.md) | Keep N copies of a pod running |
| 11 | [Deployments](Core%20concepts/02%20Workloads/Deployments.md) | Rolling updates + rollbacks on top of ReplicaSets |
| 12 | [Namespaces](Core%20concepts/02%20Workloads/Namespaces.md) | Group and isolate resources, DNS between them |

### 03 · Services

`Core concepts/03 Services/`

| # | Note | Summary |
|--:|---|---|
| 13 | [Services](Core%20concepts/03%20Services/Services.md) | A stable name + IP in front of pods |
|  | [NodePort Service](Core%20concepts/03%20Services/NodePort%20Service.md) | Expose a port on every node |
|  | [ClusterIP Service](Core%20concepts/03%20Services/ClusterIP%20Service.md) | Internal-only virtual IP, the default type |
|  | [LoadBalancer Service](Core%20concepts/03%20Services/LoadBalancer%20Service.md) | Cloud load balancer in front |

### 04 · kubectl

`Core concepts/04 kubectl/`

| # | Note | Summary |
|--:|---|---|
| 14 | [Imperative vs Declarative](Core%20concepts/04%20kubectl/Imperative%20vs%20Declarative.md) | Steps vs desired state |
| 15 | [Imperative commands (exam tips)](Core%20concepts/04%20kubectl/Imperative%20commands.md) | Exam tips, generate YAML with `--dry-run=client -o yaml` |

### Scheduling

`Scheduling/`

| Note | Summary |
|---|---|
| [Affinity and anti-affinity](Scheduling/Affinity%20and%20anti-affinity.md) | Place pods on nodes with expressions (In, NotIn, Exists), required or preferred |
| [Basics](Scheduling/Basics.md) | `nodeName`, manual scheduling, pending pods |
| [DaemonSets](Scheduling/DaemonSets.md) | - |
| [Labels and Selectors](Scheduling/Labels%20and%20Selectors.md) | Tagging and finding objects |
| [Node Selectors](Scheduling/Node%20Selectors.md) | Pin pods to nodes with matching labels |
| [Resource requirements](Scheduling/Resource%20requirements.md) | CPU and memory requests and limits per container |
| [Static Pods](Scheduling/Static%20Pods.md) | - |
| [Taints and tolerations](Scheduling/Taints%20and%20tolerations.md) | Keeping pods off nodes |

### Tools

`Tools/`

| Note | Summary |
|---|---|
| [k8s cheatsheet](Tools/k8s%20cheatsheet.md) | `kubectl` commands and my aliases |
| [Vim cheatsheet](Tools/Vim%20cheatsheet.md) | Survive editing YAML in the exam terminal |

<!-- AUTO-INDEX:END -->

## Conventions

Notes use Obsidian callouts as a type system:

| Callout | Semantics |
|---|---|
| `[!info]` | Definitions, how things work |
| `[!tip]` | Commands and shortcuts worth memorizing |
| `[!warning]` | Common mistakes, exam traps |
| `[!example]` | Worked examples, YAML manifests |
| `[!question]-` | "Check yourself" quiz, answer folded inside |

Shell conventions: `k` is aliased to `kubectl`; YAML is generated with `--dry-run=client -o yaml`, never typed from scratch.

## Usage

```sh
git clone https://github.com/mul-eun/obsidian-vault.git
# Obsidian -> Open folder as vault -> obsidian-vault/
```

## How this repo works

```text
edit note in Obsidian
  -> obsidian-git auto-commit (every 10 min)
    -> .git/hooks/pre-commit runs .scripts/update_readme.py
      -> README index (between AUTO-INDEX markers) regenerated
  -> pull --merge, push
```

Per-note summary resolution order: entry in `00 Start here` > `description:` frontmatter > override table in the script > first bullet of the note.

---

<sub>Synced by [obsidian-git](https://github.com/Vinzent03/obsidian-git). Index generated, not handwritten.</sub>
