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
> Start at [`00 Start here`](00%20Start%20here.md): the full learning path, in order, with checkboxes.

<!-- AUTO-INDEX:START -->

## Learning path

```mermaid
flowchart LR
    N0["K8s"]
    N1["Cluster Maintenance"]
    N2["Core concepts"]
    N3["Architecture"]
    N4["Workloads"]
    N5["Services"]
    N6["kubectl"]
    N7["Lifecycle Management"]
    N8["Monitoring"]
    N9["Scheduling"]
    N10["Security"]
    N11["Private"]
    N12["01-default-admin"]
    N13["02-fake-organisations"]
    N14["03-restricted-files-public"]
    N15["04-editor-becomes-admin"]
    N16["05-poisoned-email-link"]
    N17["06-outdated-packages"]
    N18["07-reusable-password-link"]
    N19["08-expired-account-access"]
    N20["09-portal-ignores-access-level"]
    N21["10-html-upload"]
    N22["11-no-form-limits"]
    N23["12-no-two-step-login"]
    N24["13-email-change-no-password"]
    N25["14-no-quick-exit"]
    N26["15-third-party-image"]
    N27["16-security-headers"]
    N28["17-consultations-plaintext"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N7
    N7 --> N8
    N8 --> N9
    N9 --> N10
    N10 --> N11
    N11 --> N12
    N12 --> N13
    N13 --> N14
    N14 --> N15
    N15 --> N16
    N16 --> N17
    N17 --> N18
    N18 --> N19
    N19 --> N20
    N20 --> N21
    N21 --> N22
    N22 --> N23
    N23 --> N24
    N24 --> N25
    N25 --> N26
    N26 --> N27
    N27 --> N28
```

## Layout

```console
$ tree --dirsfirst -P '*.md' --prune
.
├── K8s/
│   ├── Cluster Maintenance/
│   │   ├── Backup and Restore.md
│   │   └── Cluster Upgrade.md
│   ├── Core concepts/
│   │   ├── 01 Architecture/
│   │   │   ├── Docker vs containerd.md
│   │   │   ├── ETCD.md
│   │   │   ├── kube controller manager.md
│   │   │   ├── kube scheduler.md
│   │   │   ├── kube-apiserver.md
│   │   │   ├── kube-proxy.md
│   │   │   ├── kubelet.md
│   │   │   └── Kubernetes.md
│   │   ├── 02 Workloads/
│   │   │   ├── Deployments.md
│   │   │   ├── Namespaces.md
│   │   │   ├── pod.md
│   │   │   └── ReplicaSets.md
│   │   ├── 03 Services/
│   │   │   ├── ClusterIP Service.md
│   │   │   ├── LoadBalancer Service.md
│   │   │   ├── NodePort Service.md
│   │   │   └── Services.md
│   │   ├── 04 kubectl/
│   │   │   ├── Imperative commands.md
│   │   │   └── Imperative vs Declarative.md
│   │   └── 00 Start here.md
│   ├── Lifecycle Management/
│   │   ├── Autoscaling.md
│   │   ├── Commands and Arguments in Docker.md
│   │   ├── Commands and Arguments in K8s.md
│   │   ├── ConfigMaps.md
│   │   ├── Configuring Applications.md
│   │   ├── environment variables.md
│   │   ├── Multi Container Pods.md
│   │   ├── Rolling updates & rollbacks.md
│   │   └── Secrets.md
│   ├── Monitoring/
│   │   ├── Application Logs.md
│   │   └── Cluster Components.md
│   ├── Scheduling/
│   │   ├── Admission Controller.md
│   │   ├── Affinity and anti-affinity.md
│   │   ├── Basics.md
│   │   ├── Custom Schedulers.md
│   │   ├── DaemonSets.md
│   │   ├── Labels and Selectors.md
│   │   ├── Node Selectors.md
│   │   ├── Priority.md
│   │   ├── Resource requirements.md
│   │   ├── Scheduler Profiles.md
│   │   ├── Static Pods.md
│   │   └── Taints and tolerations.md
│   ├── Security/
│   │   ├── 01 README.md
│   │   ├── 02 Security Primitives.md
│   │   ├── 03 Authentication.md
│   │   └── 04 TLS Certificates.md
│   └── 00 How it all fits together.md
├── Private/
│   ├── CPC/
│   │   ├── 01-default-admin/
│   │   │   └── 01-default-admin.md
│   │   ├── 02-fake-organisations/
│   │   │   └── 02-fake-organisations.md
│   │   ├── 03-restricted-files-public/
│   │   │   └── 03-restricted-files-public.md
│   │   ├── 04-editor-becomes-admin/
│   │   │   └── 04-editor-becomes-admin.md
│   │   ├── 05-poisoned-email-link/
│   │   │   └── 05-poisoned-email-link.md
│   │   ├── 06-outdated-packages/
│   │   │   └── 06-outdated-packages.md
│   │   ├── 07-reusable-password-link/
│   │   │   └── 07-reusable-password-link.md
│   │   ├── 08-expired-account-access/
│   │   │   └── 08-expired-account-access.md
│   │   ├── 09-portal-ignores-access-level/
│   │   │   └── 09-portal-ignores-access-level.md
│   │   ├── 10-html-upload/
│   │   │   └── 10-html-upload.md
│   │   ├── 11-no-form-limits/
│   │   │   └── 11-no-form-limits.md
│   │   ├── 12-no-two-step-login/
│   │   │   └── 12-no-two-step-login.md
│   │   ├── 13-email-change-no-password/
│   │   │   └── 13-email-change-no-password.md
│   │   ├── 14-no-quick-exit/
│   │   │   └── 14-no-quick-exit.md
│   │   ├── 15-third-party-image/
│   │   │   └── 15-third-party-image.md
│   │   ├── 16-security-headers/
│   │   │   └── 16-security-headers.md
│   │   └── 17-consultations-plaintext/
│   │       └── 17-consultations-plaintext.md
│   └── CPC security fixes.md
└── Tools/
    ├── k8s cheatsheet.md
    └── Vim cheatsheet.md

31 directories, 69 files
```

## Index

### K8s

`K8s/`

| Note | Summary |
|---|---|
| [How it all fits together](K8s/00%20How%20it%20all%20fits%20together.md) | How every note connects, from kubectl to a running pod |

### Cluster Maintenance

`K8s/Cluster Maintenance/`

| Note | Summary |
|---|---|
| [Backup and Restore](K8s/Cluster%20Maintenance/Backup%20and%20Restore.md) | `--endpoints` points to the etcd server (default: localhost:2379) |
| [Cluster Upgrade](K8s/Cluster%20Maintenance/Cluster%20Upgrade.md) | - |

### Core concepts

`K8s/Core concepts/`

| Note | Summary |
|---|---|
| [Kubernetes core concepts: start here](K8s/Core%20concepts/00%20Start%20here.md) | NodePort, ClusterIP, LoadBalancer |

### 01 · Architecture

`K8s/Core concepts/01 Architecture/`

| Note | Summary |
|---|---|
| [Docker vs containerd](K8s/Core%20concepts/01%20Architecture/Docker%20vs%20containerd.md) | Kubernetes doesn't need Docker |
| [etcd](K8s/Core%20concepts/01%20Architecture/ETCD.md) | Distributed, reliable key-value store |
| [kube-controller-manager](K8s/Core%20concepts/01%20Architecture/kube%20controller%20manager.md) | Manages the controllers in Kubernetes |
| [kube-scheduler](K8s/Core%20concepts/01%20Architecture/kube%20scheduler.md) | Decides which node each pod runs on |
| [kube-apiserver](K8s/Core%20concepts/01%20Architecture/kube-apiserver.md) | Primary management component of Kubernetes |
| [kube-proxy](K8s/Core%20concepts/01%20Architecture/kube-proxy.md) | Runs on every worker node |
| [kubelet](K8s/Core%20concepts/01%20Architecture/kubelet.md) | The captain of each worker node |
| [Kubernetes](K8s/Core%20concepts/01%20Architecture/Kubernetes.md) | Runs containers across a group of machines (a cluster) |

### 02 · Workloads

`K8s/Core concepts/02 Workloads/`

| Note | Summary |
|---|---|
| [Deployments](K8s/Core%20concepts/02%20Workloads/Deployments.md) | Deploy: |
| [Namespaces](K8s/Core%20concepts/02%20Workloads/Namespaces.md) | Like family names → used to group things |
| [Pod](K8s/Core%20concepts/02%20Workloads/pod.md) | Smallest unit we can create in Kubernetes |
| [ReplicaSets](K8s/Core%20concepts/02%20Workloads/ReplicaSets.md) | Managed by the replication controller, part of kube-controller-manager |

### 03 · Services

`K8s/Core concepts/03 Services/`

| Note | Summary |
|---|---|
| [ClusterIP Service](K8s/Core%20concepts/03%20Services/ClusterIP%20Service.md) | Internal-only virtual IP, the default type |
| [LoadBalancer Service](K8s/Core%20concepts/03%20Services/LoadBalancer%20Service.md) | Cloud load balancer in front |
| [NodePort Service](K8s/Core%20concepts/03%20Services/NodePort%20Service.md) | Expose a port on every node |
| [Services](K8s/Core%20concepts/03%20Services/Services.md) | A Kubernetes object, just like pods, ReplicaSets or Deployments |

### 04 · kubectl

`K8s/Core concepts/04 kubectl/`

| Note | Summary |
|---|---|
| [Imperative commands (exam tips)](K8s/Core%20concepts/04%20kubectl/Imperative%20commands.md) | Day to day → mostly declarative (YAML files, see Imperative vs Declarative) |
| [Imperative vs Declarative](K8s/Core%20concepts/04%20kubectl/Imperative%20vs%20Declarative.md) | In IaC (and in k8s), two ways to get to the same result |

### Lifecycle Management

`K8s/Lifecycle Management/`

| Note | Summary |
|---|---|
| [Autoscaling](K8s/Lifecycle%20Management/Autoscaling.md) | - |
| [Commands and Arguments in Docker](K8s/Lifecycle%20Management/Commands%20and%20Arguments%20in%20Docker.md) | What a container runs, and what can be overridden at docker run |
| [Commands and Arguments in K8s](K8s/Lifecycle%20Management/Commands%20and%20Arguments%20in%20K8s.md) | Override the image's ENTRYPOINT and CMD from the pod spec |
| [ConfigMaps](K8s/Lifecycle%20Management/ConfigMaps.md) | Config kept outside the image, used as env vars or files |
| [Configuring Applications](K8s/Lifecycle%20Management/Configuring%20Applications.md) | Which note to open for commands, variables and config files |
| [Environment variables](K8s/Lifecycle%20Management/environment%20variables.md) | Set variables in a container, typed in or taken from another object |
| [Multi Container Pods](K8s/Lifecycle%20Management/Multi%20Container%20Pods.md) | Several containers in one pod, and which one starts first |
| [Rolling updates & rollbacks](K8s/Lifecycle%20Management/Rolling%20updates%20%26%20rollbacks.md) | How a Deployment replaces its pods, and how to go back |
| [Secrets](K8s/Lifecycle%20Management/Secrets.md) | Passwords, tokens and keys kept outside the image and the pod spec |

### Monitoring

`K8s/Monitoring/`

| Note | Summary |
|---|---|
| [Application Logs](K8s/Monitoring/Application%20Logs.md) | Read what a container prints |
| [Monitoring cluster components](K8s/Monitoring/Cluster%20Components.md) | CPU and memory use of nodes and pods with Metrics Server |

### Scheduling

`K8s/Scheduling/`

| Note | Summary |
|---|---|
| [Admission Controller](K8s/Scheduling/Admission%20Controller.md) | Check or change a request before it is stored |
| [Affinity and anti-affinity](K8s/Scheduling/Affinity%20and%20anti-affinity.md) | Place pods on nodes with expressions (In, NotIn, Exists), required or preferred |
| [Manual scheduling](K8s/Scheduling/Basics.md) | Put a pod on a node yourself, without the scheduler |
| [Custom Schedulers](K8s/Scheduling/Custom%20Schedulers.md) | Run a second scheduler and choose it per pod |
| [DaemonSets](K8s/Scheduling/DaemonSets.md) | One copy of a pod on every node |
| [Labels and Selectors](K8s/Scheduling/Labels%20and%20Selectors.md) | Tag objects with key-value pairs, then find them by those tags |
| [Node Selectors](K8s/Scheduling/Node%20Selectors.md) | Pin pods to nodes with matching labels |
| [Priority](K8s/Scheduling/Priority.md) | Which pods go first when the cluster is full |
| [Resource requirements](K8s/Scheduling/Resource%20requirements.md) | CPU and memory requests and limits per container |
| [Scheduler Profiles](K8s/Scheduling/Scheduler%20Profiles.md) | Change how the scheduler decides, by turning plugins on and off |
| [Static Pods](K8s/Scheduling/Static%20Pods.md) | Pods the kubelet runs from files, without the control plane |
| [Taints and tolerations](K8s/Scheduling/Taints%20and%20tolerations.md) | Keep pods off a node unless they tolerate its taint |

### Security

`K8s/Security/`

| Note | Summary |
|---|---|
| [01 README](K8s/Security/01%20README.md) | - |
| [02 Security Primitives](K8s/Security/02%20Security%20Primitives.md) | - |
| [03 Authentication](K8s/Security/03%20Authentication.md) | Admin |
| [04 TLS Certificates](K8s/Security/04%20TLS%20Certificates.md) | Https://en.wikipedia.org/wiki/Transport_Layer_Security |

### Private

`Private/`

| Note | Summary |
|---|---|
| [CPC: how to debug and fix the security issues](Private/CPC%20security%20fixes.md) | All 17 issues were reproduced before the fix and rechecked after it. |

### 01-default-admin

`Private/CPC/01-default-admin/`

| Note | Summary |
|---|---|
| [01. Default admin with a public password](Private/CPC/01-default-admin/01-default-admin.md) | `database/migrations/2026_08_19_225850_seed_application_data.php:14` |

### 02-fake-organisations

`Private/CPC/02-fake-organisations/`

| Note | Summary |
|---|---|
| [02. Invented crisis centres shown as real](Private/CPC/02-fake-organisations/02-fake-organisations.md) | `database/seeders/OrganizationSeeder.php:60` |

### 03-restricted-files-public

`Private/CPC/03-restricted-files-public/`

| Note | Summary |
|---|---|
| [03. Police/NGO-only files are public](Private/CPC/03-restricted-files-public/03-restricted-files-public.md) | `app/Models/Resource.php:164` |

### 04-editor-becomes-admin

`Private/CPC/04-editor-becomes-admin/`

| Note | Summary |
|---|---|
| [04. Editors can make themselves admin](Private/CPC/04-editor-becomes-admin/04-editor-becomes-admin.md) | `app/Filament/Resources/Users/UserResource.php (no access check)` |

### 05-poisoned-email-link

`Private/CPC/05-poisoned-email-link/`

| Note | Summary |
|---|---|
| [05. Admin emails can carry a fake link](Private/CPC/05-poisoned-email-link/05-poisoned-email-link.md) | `bootstrap/app.php:17` |

### 06-outdated-packages

`Private/CPC/06-outdated-packages/`

| Note | Summary |
|---|---|
| [06. Outdated packages](Private/CPC/06-outdated-packages/06-outdated-packages.md) | `composer.lock` |

### 07-reusable-password-link

`Private/CPC/07-reusable-password-link/`

| Note | Summary |
|---|---|
| [07. Password link works more than once](Private/CPC/07-reusable-password-link/07-reusable-password-link.md) | `app/Notifications/AccountApproved.php:24` |

### 08-expired-account-access

`Private/CPC/08-expired-account-access/`

| Note | Summary |
|---|---|
| [08. Expired accounts keep access](Private/CPC/08-expired-account-access/08-expired-account-access.md) | `app/Models/User.php:112` |

### 09-portal-ignores-access-level

`Private/CPC/09-portal-ignores-access-level/`

| Note | Summary |
|---|---|
| [09. Portal ignores "MAI only"](Private/CPC/09-portal-ignores-access-level/09-portal-ignores-access-level.md) | `resources/views/pages/portal-resources.blade.php:19` |

### 10-html-upload

`Private/CPC/10-html-upload/`

| Note | Summary |
|---|---|
| [10. Editors can upload web pages](Private/CPC/10-html-upload/10-html-upload.md) | `app/Filament/Support/LimitedFileUpload.php:12` |

### 11-no-form-limits

`Private/CPC/11-no-form-limits/`

| Note | Summary |
|---|---|
| [11. Public forms have no limits](Private/CPC/11-no-form-limits/11-no-form-limits.md) | `app/Actions/Fortify/CreateNewUser.php:25` |

### 12-no-two-step-login

`Private/CPC/12-no-two-step-login/`

| Note | Summary |
|---|---|
| [12. No two-step login for staff](Private/CPC/12-no-two-step-login/12-no-two-step-login.md) | `app/Providers/Filament/AdminPanelProvider.php:31` |

### 13-email-change-no-password

`Private/CPC/13-email-change-no-password/`

| Note | Summary |
|---|---|
| [13. Email can be changed without a password](Private/CPC/13-email-change-no-password/13-email-change-no-password.md) | `resources/views/pages/account.blade.php:28` |

### 14-no-quick-exit

`Private/CPC/14-no-quick-exit/`

| Note | Summary |
|---|---|
| [14. No quick exit button](Private/CPC/14-no-quick-exit/14-no-quick-exit.md) | `resources/views/layouts/app.blade.php:34` |

### 15-third-party-image

`Private/CPC/15-third-party-image/`

| Note | Summary |
|---|---|
| [15. Homepage photo tells Unsplash who visits](Private/CPC/15-third-party-image/15-third-party-image.md) | `resources/views/pages/home.blade.php:46` |

### 16-security-headers

`Private/CPC/16-security-headers/`

| Note | Summary |
|---|---|
| [16. No security headers](Private/CPC/16-security-headers/16-security-headers.md) | `bootstrap/app.php (no header middleware)` |

### 17-consultations-plaintext

`Private/CPC/17-consultations-plaintext/`

| Note | Summary |
|---|---|
| [17. Consultation text is not encrypted](Private/CPC/17-consultations-plaintext/17-consultations-plaintext.md) | `app/Models/Consultation.php:28` |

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
