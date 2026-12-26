---
tags:
  - k8s
  - scheduling
  - notRTFM
aliases:
  - static pod
description: Pods the kubelet runs from files, without the control plane
Documentation: https://kubernetes.io/docs/concepts/workloads/pods/static-pods/
Lab: https://uklabs.kodekloud.com/topic/practice-test-static-pods-2/
---
# 🗿 Static Pods

- the [[kubelet]] runs every pod file it finds in a folder on its node
- needs no API server, no [[kube scheduler|scheduler]], no controllers
- this is how kubeadm runs the control plane itself

## YAML

A normal pod, saved on the node as `/etc/kubernetes/manifests/web.yaml`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
spec:
  containers:
    - name: web
      image: nginx:alpine
```

## How it works

| You | The kubelet |
|---|---|
| add a file | starts the pod |
| change the file | recreates the pod |
| remove the file | stops the pod |

- the folder is `staticPodPath` in the kubelet config, usually `/etc/kubernetes/manifests`
- in `k get pods` you see a read-only **mirror pod**, named `<pod>-<node>`, e.g. `web-node01`

| | Static pod | [[DaemonSets\|DaemonSet]] |
|---|---|---|
| created by | kubelet, from a file | DaemonSet controller, through the API |
| works without a control plane | yes | no |
| used for | control plane components | agents on every node |

## Commands

```bash
# on the node
grep staticPodPath /var/lib/kubelet/config.yaml
ls /etc/kubernetes/manifests

# from kubectl: static pods are owned by a Node
k get pod <name> -n <namespace> -o jsonpath='{.metadata.ownerReferences[0].kind}'

# create the file fast
k run web --image=nginx:alpine --dry-run=client -o yaml > web.yaml
```

## Watch out

- `k delete pod` doesn't help, it comes back → delete the **file**
- only pods: no Deployments or ReplicaSets in that folder
- can't use ConfigMaps, Secrets or ServiceAccounts
- `--pod-manifest-path` is the old, deprecated kubelet flag for the same folder

## Check yourself

> [!question]- How do you recognise a static pod in `k get pods -A`?
> Its name ends with the node name, and its owner is a `Node`.

> [!question]- How do you delete one?
> Go to that node and remove the file.
