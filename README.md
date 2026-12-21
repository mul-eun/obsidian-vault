<div align="center">

# ☸️ Kubernetes Notes

**My Obsidian vault for learning Kubernetes, from the control plane to `kubectl` muscle memory.**

![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Obsidian](https://img.shields.io/badge/Obsidian-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![Status](https://img.shields.io/badge/status-learning-F59E0B?style=for-the-badge)

</div>

---

## 📖 About

These are my study notes on Kubernetes, written while preparing for the **Certified Kubernetes Administrator (CKA)** exam. Each note explains one concept in plain words, with diagrams, YAML examples, and a short **Check yourself** quiz at the end.

The notes are written for [Obsidian](https://obsidian.md), but they're plain Markdown, so you can read them right here on GitHub too.

> [!TIP]
> New here? Start with **[00 Start here](Core%20concepts/00%20Start%20here.md)**. It has the full learning path with checkboxes.

---

## 🗺️ Learning path

```mermaid
flowchart LR
    A["🏗️ Architecture"] --> B["📦 Workloads"]
    B --> C["🌐 Services"]
    C --> D["⌨️ kubectl"]
    D --> E["🎯 Scheduling"]
```

### 🏗️ 01 · Architecture

| # | Note | What it covers |
|:-:|---|---|
| 1 | [Kubernetes](Core%20concepts/01%20Architecture/Kubernetes.md) | The big picture: master and worker nodes |
| 2 | [Docker vs containerd](Core%20concepts/01%20Architecture/Docker%20vs%20containerd.md) | What actually runs the containers |
| 3 | [etcd](Core%20concepts/01%20Architecture/ETCD.md) | Where the cluster state lives |
| 4 | [kube-apiserver](Core%20concepts/01%20Architecture/kube-apiserver.md) | The front door to the cluster |
| 5 | [kube-controller-manager](Core%20concepts/01%20Architecture/kube%20controller%20manager.md) | Keeps the cluster in the desired state |
| 6 | [kube-scheduler](Core%20concepts/01%20Architecture/kube%20scheduler.md) | Decides where pods run |
| 7 | [kubelet](Core%20concepts/01%20Architecture/kubelet.md) | The captain of each worker node |
| 8 | [kube-proxy](Core%20concepts/01%20Architecture/kube-proxy.md) | Networking between services |

### 📦 02 · Workloads

| # | Note | What it covers |
|:-:|---|---|
| 9 | [Pods](Core%20concepts/02%20Workloads/pod.md) | The smallest thing you deploy |
| 10 | [ReplicaSets](Core%20concepts/02%20Workloads/ReplicaSets.md) | Keep N copies of a pod running |
| 11 | [Deployments](Core%20concepts/02%20Workloads/Deployments.md) | Rolling updates and rollbacks |
| 12 | [Namespaces](Core%20concepts/02%20Workloads/Namespaces.md) | Group and isolate resources |

### 🌐 03 · Services

| # | Note | What it covers |
|:-:|---|---|
| 13 | [Services](Core%20concepts/03%20Services/Services.md) | A stable name and IP in front of pods |
| | ↳ [NodePort](Core%20concepts/03%20Services/NodePort%20Service.md) | Expose a port on every node |
| | ↳ [ClusterIP](Core%20concepts/03%20Services/ClusterIP%20Service.md) | Internal-only virtual IP |
| | ↳ [LoadBalancer](Core%20concepts/03%20Services/LoadBalancer%20Service.md) | Cloud load balancer in front |

### ⌨️ 04 · kubectl

| # | Note | What it covers |
|:-:|---|---|
| 14 | [Imperative vs Declarative](Core%20concepts/04%20kubectl/Imperative%20vs%20Declarative.md) | Steps vs desired state |
| 15 | [Imperative commands](Core%20concepts/04%20kubectl/Imperative%20commands.md) | Exam tips, `--dry-run=client -o yaml` |

### 🎯 Scheduling

| Note | What it covers |
|---|---|
| [Basics](Scheduling/Basics.md) | `nodeName`, manual scheduling, pending pods |
| [Labels and Selectors](Scheduling/Labels%20and%20Selectors.md) | Tagging and finding objects |
| [Taints and tolerations](Scheduling/Taints%20and%20tolerations.md) | Keeping pods off nodes |

---

## 🧰 Cheat sheets

Keep these open while practising:

- ☸️ **[k8s cheatsheet](Tools/k8s%20cheatsheet.md)**: `kubectl` commands and my aliases
- ✏️ **[Vim cheatsheet](Tools/Vim%20cheatsheet.md)**: survive editing YAML in the exam terminal

---

## 🎨 How the notes are written

Every note uses callouts so the important parts stand out:

| Callout | Used for |
|---|---|
| ℹ️ **Info** | Definitions and how things work |
| 💡 **Tip** | Commands and shortcuts worth remembering |
| ⚠️ **Watch out** | Common mistakes and exam traps |
| 📝 **Example** | Worked examples and YAML |
| ❓ **Check yourself** | Quiz questions, answer hidden inside |

> [!NOTE]
> Some Obsidian-only features, like `[[wiki links]]`, collapsible callouts and the graph view, look best inside Obsidian. To get the full experience, clone the repo and open the folder as a vault.

---

## 🚀 Use it yourself

```bash
git clone https://github.com/mul-eun/obsidian-vault.git
```

Then in Obsidian: **Open folder as vault** → choose `obsidian-vault`.

<div align="center">

---

*Synced automatically with [Obsidian Git](https://github.com/Vinzent03/obsidian-git) · Happy learning! 🚢*

</div>
