---
tags:
  - k8s
  - lifecycle
aliases:
  - command and args
description: Override the image's ENTRYPOINT and CMD from the pod spec
Documentation: https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/
Lab: https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/54a703bb-467f-40a5-90ee-c4fcf479501c/lesson/49e5be6e-01d4-4d07-b551-a93d617d4bfa?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
---
# ⌨️ Commands and Arguments in K8s

- override what the image runs, without rebuilding it
- `command` → replaces `ENTRYPOINT`, `args` → replaces `CMD` (see [[Commands and Arguments in Docker]])

## YAML

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: sleeper
spec:
  containers:
    - name: sleeper
      image: ubuntu
      command: ["sleep"]
      args: ["10"]          # strings → quote numbers
```

## How it works

For an image with `ENTRYPOINT ["sleep"]` and `CMD ["5"]`:

| In the pod | Runs |
|---|---|
| nothing | `sleep 5` |
| `args: ["10"]` | `sleep 10` |
| `command: ["echo"]` | `echo` (the image's `CMD` is dropped) |
| `command: ["echo"]`, `args: ["hi"]` | `echo hi` |

- use a [[environment variables|variable]] in them → `$(NAME)`, not `$NAME`
- need pipes or `&&` → `command: ["sh", "-c", "date && sleep 10"]`

## Commands

```bash
k run sleeper --image=ubuntu -- 10                      # after -- → args
k run sleeper --image=ubuntu --command -- sleep 10      # with --command → command
k get pod sleeper -o jsonpath='{.spec.containers[0].command}'
```

## Watch out

> [!warning] The names don't match Docker
> `command` is **not** `CMD`. It is `ENTRYPOINT`.

- `k run`: put every kubectl flag **before** `--`; `-- 10 --dry-run=client` really creates the pod
- can't be changed on a running pod → `k replace --force -f pod.yaml`

## Check yourself

> [!question]- You set only `command`. What happens to the image's `CMD`?
> It is ignored.

> [!question]- How do you pass a different argument and keep the image's program?
> Set only `args`.
