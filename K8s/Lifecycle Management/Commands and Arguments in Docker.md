---
tags:
  - docker
  - lifecycle
aliases:
  - ENTRYPOINT and CMD
description: What a container runs, and what can be overridden at docker run
Documentation: https://docs.docker.com/reference/dockerfile/
Lab:
---
# 🐳 Commands and Arguments in Docker

- a container runs **one process**, it does not host an OS like a VM
- process ends or crashes → container exits

## Dockerfile

```dockerfile
FROM ubuntu
# the program
ENTRYPOINT ["sleep"]
# its default argument
CMD ["5"]
```

## How it works

| Instruction | Role | Extra words in `docker run <image> ...` |
|---|---|---|
| `ENTRYPOINT` | the program | are appended to it |
| `CMD` | default arguments, or the whole command if there is no `ENTRYPOINT` | replace it |

With the image above, named `sleeper`:

| Command | Runs |
|---|---|
| `docker run sleeper` | `sleep 5` |
| `docker run sleeper 10` | `sleep 10` |
| `docker run --entrypoint echo sleeper hi` | `echo hi` |

## Commands

```bash
docker build -t sleeper .
docker run sleeper 10
docker ps -a                    # shows exited containers too
docker inspect -f '{{.Config.Entrypoint}} {{.Config.Cmd}}' sleeper
```

## Watch out

> [!warning] Use the JSON form: `["sleep", "5"]`
> - `CMD sleep 5` really runs `/bin/sh -c "sleep 5"` → the shell gets the stop signal, not your app
> - `["sleep 5"]` is wrong: it looks for a program called `sleep 5`

- comments need their own line: `CMD ["5"]  # text` breaks the JSON form

## Check yourself

> [!question]- Why does `docker run ubuntu` exit immediately?
> Its `CMD` is `bash`. Without a terminal, bash has nothing to do and ends, so the container ends.

> [!question]- What does `docker run sleeper 10` replace?
> Only `CMD`. The `ENTRYPOINT` stays.

See also: [[Commands and Arguments in K8s]]
