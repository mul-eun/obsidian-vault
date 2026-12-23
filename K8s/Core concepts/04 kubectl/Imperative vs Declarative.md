---
tags:
  - k8s
  - kubectl
aliases:
  - imperative
  - declarative
---
# 🧭 Imperative vs Declarative

- in IaC (and in k8s), two ways to get to the same result
- imperative → **how**: you give the steps, one by one
- declarative → **what**: you describe the end state, the tool figures out the steps

## Example: an nginx web server

- imperative:
	- provision a VM named `webserver`
	- install NGINX
	- edit the config file to use port 8080
	- edit the config file to web path `/var/www/nginx`
	- load web pages from the GIT repo
	- start nginx
- declarative:

```yaml
VM Name: webserver
Package: nginx
Port: 8080
Path: /var/www/nginx
Code: GIT Repo - X
```

## In k8s

- imperative → commands, see [[Imperative commands]]
	- `k run`, `k create deployment`, `k expose`
	- `k edit`, `k scale`, `k set image`
	- `k create -f`, `k replace -f`, `k delete -f`
- declarative → files + `k apply -f`
	- creates the object if it doesn't exist, updates it if it does
	- `k apply -f <folder>/` → applies every file in it
