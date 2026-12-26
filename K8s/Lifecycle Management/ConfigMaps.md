---
tags:
  - k8s
  - lifecycle
  - environment
aliases:
  - ConfigMap
description: Config kept outside the image, used as env vars or files
Documentation: https://kubernetes.io/docs/concepts/configuration/configmap/
Lab: https://uklabs.kodekloud.com/topic/practice-test-env-variables-2/
---
# ⚙️ ConfigMaps

- key-value config stored **outside** the image → same image, different config per environment
- namespaced: a [[pod]] can only use ConfigMaps from its **own namespace**
- max **1 MiB**

## YAML

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:                     # no spec!
  APP_COLOR: pink
  APP_PORT: "8080"        # values are strings → quote numbers and booleans
```

## How it works

| I want | Field | After a ConfigMap change |
|---|---|---|
| all keys as env vars | `envFrom.configMapRef` | needs a pod restart |
| one key as an env var | `env.valueFrom.configMapKeyRef` | needs a pod restart |
| keys as files | `volumes.configMap` | files update by themselves, after a short delay |

All three in one pod (normally you pick one):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app
spec:
  containers:
    - name: app
      image: nginx:alpine
      envFrom:                      # all keys
        - configMapRef:
            name: app-config
      env:                          # one key, can be renamed
        - name: COLOR
          valueFrom:
            configMapKeyRef:
              name: app-config
              key: APP_COLOR
      volumeMounts:                 # /etc/app/APP_COLOR, /etc/app/APP_PORT
        - name: config
          mountPath: /etc/app
  volumes:
    - name: config
      configMap:
        name: app-config
```

- same variable in both `env` and `envFrom` → `env` wins
- mounted with `subPath` → the file does **not** update
- `immutable: true` on the ConfigMap → can't be edited, only deleted and recreated

## Commands

```bash
k create cm app-config --from-literal=APP_COLOR=pink --from-literal=APP_PORT=8080
k create cm app-config --from-file=app.properties       # key = file name, value = content
k create cm app-config --from-env-file=app.env          # one key per line
k get cm app-config -o yaml
k exec app -- env                                       # what the container really got
k rollout restart deploy/<name>                         # pick up changed env vars
```

- add `--dry-run=client -o yaml` to a `create` → prints the YAML instead of creating it

## Watch out

> [!warning] Not for secrets
> Values are plain text. Passwords, tokens and keys go in a [[Secrets|Secret]].

| Pod status | Cause |
|---|---|
| `CreateContainerConfigError` | env vars: ConfigMap or key doesn't exist |
| stuck in `ContainerCreating` | volume: ConfigMap doesn't exist |

- `k describe pod <name>` → Events show which name is missing
- `optional: true` on the reference → the pod starts without it

## Check yourself

> [!question]- You changed `APP_COLOR` but the app still shows the old color. Why?
> Env vars are read once, when the container starts. Restart the pods.

> [!question]- `envFrom` or `env`?
> `envFrom` for every key, `env` for a single key or a different variable name.

> [!question]- Can a pod in `dev` use a ConfigMap from `default`?
> No, only from its own namespace.

See also: [[Secrets]] · [[environment variables]] · [[Configuring Applications]]
