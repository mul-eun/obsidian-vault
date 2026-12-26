---
aliases:
tags:
  - lifecycle
  - environment
Documentation:
Lab: https://uklabs.kodekloud.com/topic/practice-test-env-variables-2/
apiVersion: v1
kind: ConfigMap
---
kubectl create configmap
kubectl get configmaps
kubectl describe configmaps


metadata.name: app-config
data: <key-value>

in pods we do 
spec.containers.envFrom.configMapRef: name: app-config

