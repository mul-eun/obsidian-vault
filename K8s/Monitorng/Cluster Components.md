---
tags:
  - monitoring
Documentation:
Lab: https://uklabs.kodekloud.com/topic/practice-test-monitor-cluster-components-2/
---

Using metrics server (in-memory monitoring only)


Flow is kubelet contains cAdvisor that retrieves performance metrics from pods and expose them through kubelet API to send to Metrics Server 

**minikube addons enable metrics-server**

