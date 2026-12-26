---
tags:
  - k8s
  - lifecycle
  - environment
aliases:
  - env
  - env vars
description: Set variables in a container, typed in or taken from another object
Documentation: https://kubernetes.io/docs/tasks/inject-data-application/define-environment-variable-container/
Lab:
---
# 🌱 Environment variables

- set per **container**, in `spec.containers[].env`
- read once, when the container starts

## YAML

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: webapp
spec:
  containers:
    - name: webapp
      image: nginx:alpine
      env:
        - name: APP_COLOR
          value: pink             # typed in
        - name: DB_PASSWORD
          valueFrom:              # taken from another object
            secretKeyRef:
              name: db-secret
              key: password
```

## How it works

| Value comes from | Field |
|---|---|
| the pod spec | `value` |
| a [[ConfigMaps\|ConfigMap]] | `valueFrom.configMapKeyRef` |
| a [[Secrets\|Secret]] | `valueFrom.secretKeyRef` |
| the pod itself (name, IP, node) | `valueFrom.fieldRef`, e.g. `fieldPath: status.podIP` |

- all keys of a ConfigMap or Secret at once → `envFrom`
- build on an earlier variable → `value: "http://$(HOST)"`

## Commands

```bash
k run webapp --image=nginx:alpine --env=APP_COLOR=pink
k set env deploy/<name> APP_COLOR=blue      # starts a rollout
k set env deploy/<name> APP_COLOR-          # trailing - removes it
k set env deploy/<name> --list
k exec webapp -- env                        # what the container really got
```

## Watch out

> [!warning] Never type a password in `value`
> It ends up in git and in `k get pod -o yaml`. Use a Secret.

- values are strings → quote numbers and booleans: `value: "8080"`
- `value` and `valueFrom` can't be used together for one variable
- can't be changed on a running pod → recreate it, or change the Deployment

## Check yourself

> [!question]- `value` or `valueFrom`?
> `value` for text you type in, `valueFrom` to read it from a ConfigMap, a Secret or the pod.

> [!question]- What is wrong with `- name: APP_COLOR` followed by `color: pink`?
> The field is always called `value`: `value: pink`.
