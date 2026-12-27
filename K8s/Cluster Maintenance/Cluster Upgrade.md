---
tags:
Documentation:
Lab: https://uklabs.kodekloud.com/topic/practice-test-cluster-upgrade-process-2/
---
kube-apiserver ver X
controller-manager X-1
kube-scheduler X-1
kubelet X-3
kube-proxy X-3
kubectl X+1 > X-1


if we're at v1.10 and v1.11 and v1.12 is released... only the 3 recent minor version are suppported. 

When v1.13 is released, v1.10 is un-supported


if Cluster is managed, Google K engine upgrade is easy

if we deploy it with kubeadm the tool can help us plan and apply the upgrade

