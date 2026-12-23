---
tags: [k8s, control-plane]
aliases: [etcd, etcdctl]
---
# 🗄️ etcd

- distributed, reliable **key-value store**
- in [[Kubernetes]]: runs on the [[Kubernetes#Master node (control plane)|master node]], holds the whole cluster state

## Ways to store data

- relational DBs (tables)
	- strict schema
	- new info = new column → affects every row (empty cells for rows that don't need it)
	- complex queries, good perf, but rigid
- document stores
	- each record is a document → records can have different fields
- key-value stores
	- key → value
	- no shared schema → adding info to one record doesn't affect others

```bash
etcdctl put key1 value1
etcdctl get key1
# key1
# value1
```

## etcd in Kubernetes

- stores everything: nodes, [[pod|pods]], configs, secrets, accounts, roles...
- important: a change is only **complete** once it's written to etcd
- only the [[kube-apiserver]] talks to etcd directly
- everything lives under `/registry`

```bash
etcdctl get / --prefix --keys-only
# /registry/pods/...
# /registry/deployments/...
```

### Running etcd

- kubeadm → pod in `kube-system`, defined in `/etc/kubernetes/manifests/etcd.yaml`
- manual → download the binary, run as a service
- ports
	- **2379** → clients (`--advertise-client-urls`), the kube-apiserver connects here
	- **2380** → etcd members talk to each other

```bash
kubectl get pods -n kube-system
kubectl exec etcd-master -n kube-system -- etcdctl <command>
```

### High availability

- HA = several master nodes, each with its own etcd instance → together one etcd cluster
- `--initial-cluster` → lists every etcd member, so they find each other + stay in sync

```bash
--initial-cluster controller-0=https://${CONTROLLER0_IP}:2380,controller-1=https://${CONTROLLER1_IP}:2380
```

## etcdctl commands

- 2 API versions, different commands
- back up
	- v2: `etcdctl backup`
	- v3: `etcdctl snapshot save`
- health check
	- v2: `etcdctl cluster-health`
	- v3: `etcdctl endpoint health`
- write a key
	- v2: `etcdctl set` / `etcdctl mk`
	- v3: `etcdctl put`
- read a key
	- v2 + v3: `etcdctl get`
- make a directory
	- v2: `etcdctl mkdir`
	- v3: no directories, keys are flat
- set the version → `export ETCDCTL_API=3`
	- v3 is the default since etcdctl 3.4
	- check: `etcdctl version`

### Certificates

- etcdctl needs certificates to authenticate to the etcd API server
- on the etcd master → `/etc/kubernetes/pki/etcd/`
	- `--cacert /etc/kubernetes/pki/etcd/ca.crt`
	- `--cert /etc/kubernetes/pki/etcd/server.crt`
	- `--key /etc/kubernetes/pki/etcd/server.key`
- important: no certificates = connection refused
- the [[kube-apiserver]] uses certificates the same way (covered in the security notes)

```bash
kubectl exec etcd-master -n kube-system -- sh -c "ETCDCTL_API=3 etcdctl get / --prefix --keys-only --limit=10 \
  --cacert /etc/kubernetes/pki/etcd/ca.crt \
  --cert /etc/kubernetes/pki/etcd/server.crt \
  --key /etc/kubernetes/pki/etcd/server.key"
```

## Check yourself

> [!question]- Which component writes to etcd?
> Only the [[kube-apiserver]].

> [!question]- What's the v3 command to back up etcd?
> `etcdctl snapshot save <file>`

> [!question]- What does `--initial-cluster` do?
> Lists every etcd member in an HA setup so they can find each other and stay in sync.
