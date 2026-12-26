---
tags:
  - k8s
  - lifecycle
  - environment
aliases:
  - Secret
description: Passwords, tokens and keys kept outside the image and the pod spec
Documentation: https://kubernetes.io/docs/concepts/configuration/secret/
Lab: https://uklabs.kodekloud.com/topic/practice-test-secrets-2/
---
# 🔐 Secrets

- a [[ConfigMaps|ConfigMap]] for sensitive values: passwords, tokens, keys
- same rules: namespaced, max **1 MiB**, used as env vars or files
- values are stored as **base64**, which is encoding, **not encryption**

## YAML

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: app-secret
type: Opaque                          # the default: any key-value pairs
data:                                 # values must be base64
  DB_HOST: bXlzcWw=                   # echo -n "mysql" | base64
stringData:                           # plain text, Kubernetes encodes it for you
  DB_USER: root
  DB_PASSWORD: <YOUR_DB_PASSWORD>     # never commit the real one to git
```

- `stringData` is write-only: it is merged into `data`, and wins if a key is in both

## How it works

| I want | Field |
|---|---|
| all keys as env vars | `envFrom.secretRef` |
| one key as an env var | `env.valueFrom.secretKeyRef` |
| keys as files | `volumes.secret` (with `secretName`, not `name`) |

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app
spec:
  containers:
    - name: app
      image: nginx:alpine
      envFrom:                        # all keys
        - secretRef:
            name: app-secret
      volumeMounts:                   # /etc/secrets/DB_PASSWORD, already decoded
        - name: secret
          mountPath: /etc/secrets
          readOnly: true
  volumes:
    - name: secret
      secret:
        secretName: app-secret
```

- the container always gets the **decoded** value
- mounted files live in memory (tmpfs), not on the node's disk
- when a change reaches the pod → same as [[ConfigMaps#How it works|ConfigMaps]]

| Type | For |
|---|---|
| `Opaque` | anything |
| `kubernetes.io/dockerconfigjson` | logging in to a private registry, used by `imagePullSecrets` |
| `kubernetes.io/tls` | a certificate and its key |

## Commands

```bash
k create secret generic app-secret --from-literal=DB_USER=root --from-literal=DB_PASSWORD='<YOUR_DB_PASSWORD>'
k create secret generic app-secret --from-env-file=app.env           # one key per line
k create secret generic app-secret --from-file=app_secret.properties # key = file name, value = content
k get secrets
k describe secret app-secret                                         # keys and sizes, no values
k get secret app-secret -o jsonpath='{.data.DB_HOST}' | base64 -d    # read one value
```

- `--from-literal` leaves the value in your shell history → use a file for real passwords

## Watch out

> [!warning] base64 hides nothing
> Anyone who can read the Secret, or **create a pod** in its namespace, can get the value.

- not encrypted in [[ETCD]] by default → turn on [encryption at rest](https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/)
- limit who can `get`, `list` and `watch` Secrets with RBAC
- keep Secret manifests out of git
- `echo` without `-n` also encodes the line break → wrong password
- plain text under `data` → `illegal base64 data`, or a wrong value if it happens to be valid base64
- missing Secret or key → same pod errors as a missing [[ConfigMaps#Watch out|ConfigMap]]

## Check yourself

> [!question]- Is a Secret encrypted?
> No, only base64-encoded, unless encryption at rest is turned on for etcd.

> [!question]- `data` or `stringData`?
> `data` for values that are already base64, `stringData` for plain text.

> [!question]- The password looks right, but the login fails. What do you check first?
> A line break at the end, from `echo` without `-n`. Decode it with `base64 -d | xxd`.

See also: [[ConfigMaps]] · [[environment variables]] · [[Configuring Applications]]
