---
aliases:
Documentation: https://kubernetes.io/docs/concepts/workloads/pods/static-pods/
Lab: https://uklabs.kodekloud.com/topic/practice-test-static-pods-2/
tags:
  - notRTFM
---

What if there were no nodes, nothing, no Control Plane... just a worker node with a kubelet

/etc/kubernetes/manifests -- is how the kubelet manages all pods, updates / deletes pods based on these files

can only create pods like this

--pod-manifest-path