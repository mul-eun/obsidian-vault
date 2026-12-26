---
tags:
  - k8s
  - lifecycle
aliases:
  - application configuration
description: Which note to open for commands, variables and config files
Documentation: https://kubernetes.io/docs/concepts/configuration/
Lab:
---
# 🧭 Configuring Applications

- one image, different behaviour per environment → configure it **from the pod spec**, don't rebuild it

## How it works

| I want to change | Field in `spec.containers[]` | Note |
|---|---|---|
| what process runs | `command`, `args` | [[Commands and Arguments in K8s]] |
| a few variables | `env` | [[environment variables]] |
| variables or files shared by several pods | `envFrom`, `volumeMounts` | [[ConfigMaps]] |
| passwords, tokens, keys | same fields, from a `Secret` | [[environment variables#How it works\|secretKeyRef]] |

- where the image's defaults come from → [[Commands and Arguments in Docker]]
- how a change reaches running pods → [[Rolling updates & rollbacks]]

## Check yourself

> [!question]- The same image must run in dev and prod with different settings. What do you change?
> The pod spec (`env`, ConfigMap, `args`), not the image.
