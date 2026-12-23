---
tags:
  - notRTFM
Documentation: https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/
Lab: https://uklabs.kodekloud.com/topic/practice-test-daemonsets-2/
---

Ensure 1 copy is always present on ALL nodes (e.g. montiorin agent, log collector etc)

e.g. ensure a pod runs on all selected nodes 

pods that usually would run with this are:
- cluster storage
- logs collection
- node monitorin daemon
