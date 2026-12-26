---
tags:
  - k8s
  - scheduling
aliases:
  - admission controllers
  - admission webhooks
description: Check or change a request before it is stored
Documentation: https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/
Lab: https://app.kodekloud.com/learn/courses/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/d9398583-1f11-4b74-a8ee-2bc0790f3193
---
# 🛂 Admission Controller

- plugins in the [[kube-apiserver]] that see a request **after** permissions are checked and **before** it is stored
- permissions (RBAC) say **who** may create a pod; admission says **what** the pod may look like

## YAML

Turn plugins on or off, in `/etc/kubernetes/manifests/kube-apiserver.yaml`:

```yaml
- --enable-admission-plugins=NodeRestriction,NamespaceAutoProvision
- --disable-admission-plugins=DefaultStorageClass
```

Use your own rules, on your own server:

```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
metadata:
  name: pod-policy
webhooks:
  - name: pod-policy.example.com
    rules:                          # which requests to send
      - apiGroups: [""]
        apiVersions: ["v1"]
        operations: ["CREATE"]
        resources: ["pods"]
        scope: Namespaced
    clientConfig:                   # where to send them, HTTPS only
      service:
        namespace: webhook
        name: webhook-service
      caBundle: ""                  # base64 of the CA certificate
    admissionReviewVersions: ["v1"]
    sideEffects: None
    failurePolicy: Fail             # server down → reject
```

## How it works

```mermaid
flowchart LR
    R[request] --> AN["who are you?<br/>authentication"] --> AZ["may you?<br/>authorization"] --> M["mutating<br/>may change it"] --> V["validating<br/>yes or no"] --> E[("etcd")]
```

| Type | Can | Example |
|---|---|---|
| mutating | change the request | `DefaultStorageClass` adds a storage class |
| validating | accept or reject | `NamespaceLifecycle` rejects a namespace that doesn't exist |

- **mutating runs first**, so validating checks the final version
- some plugins do both, e.g. `LimitRanger` ([[Resource requirements|LimitRange]])
- own rules → a `MutatingWebhookConfiguration` or `ValidatingWebhookConfiguration`
- simple own checks without a server → `ValidatingAdmissionPolicy`

## Commands

```bash
# which plugins are on by default
k exec -n kube-system <kube-apiserver-pod> -- kube-apiserver -h | grep enable-admission-plugins
# what this cluster adds
grep admission-plugins /etc/kubernetes/manifests/kube-apiserver.yaml

k get validatingwebhookconfigurations,mutatingwebhookconfigurations
```

## Watch out

- only for create, update, delete and connect; reading (`get`, `list`) is never checked
- `--enable-admission-plugins` **adds** to the defaults, it doesn't replace them
- saving that file restarts the API server → `k` stops working for a moment
- `failurePolicy: Fail` with a broken webhook blocks every matching request

## Check yourself

> [!question]- Why does mutating run before validating?
> So the check sees the object as it will be stored.

> [!question]- RBAC allows a user to create pods. How do you forbid images from Docker Hub?
> With a validating admission rule. RBAC can't look inside the pod.

> [!question]- Which plugin creates a missing namespace automatically?
> `NamespaceAutoProvision`. It is off by default.
