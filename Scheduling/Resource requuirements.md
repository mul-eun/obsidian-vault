---
tags:
Documentation:
Lab: https://uklabs.kodekloud.com/topic/practice-test-resource-limits-2/
---

spec.resources
requests.memory: 1Gi
cpu: 2
limits. memory: 2Gi
cpu: 4

If it need more, it is throttled, with CPU, but not with memory... it can use more mem than its limit, and it will be termianted (OOM Error)


Behavior CPU 
* with any limit set, one pod can consume all CPU resources, any other POD would have trouble being assigned to node
* no req, limits yes: we assume req = limit 
* req set, limit set: ideal, issue is if pod1 needs more CPU and pod2 is not using much CPU, we do not want to limit POD 1 of CPU as long as POD 2 does not need it
* req set, limit not: any pod can consume as many CPU as available, if POD 2 requires additional CPU, it will be guaranteed its req CPU cycle (the most ideal setup)

Behavior memory:
* no req, no limit: POD1 can consume all mem, prevents POD2 of using memory
* no req, spec limit: req = limit 
* set req, set limit
* set req, no limit: any pod can cosnume as much mem as availalbe, POD1 needs more memory? It could kill POD2 and free up memory
LimitRange exists

Resource Quotas
#### Edit a POD

Remember, you CANNOT edit specifications of an existing POD other than the below.

- spec.containers[*].image
    
- spec.initContainers[*].image
    
- spec.activeDeadlineSeconds
    
- spec.tolerations
    

For example you cannot edit the environment variables, service accounts, resource limits (all of which we will discuss later) of a running pod. But if you really want to, you have 2 options:

1. Run the `kubectl edit pod <pod name>` command.  This will open the pod specification in an editor (vi editor). Then edit the required properties. When you try to save it, you will be denied. This is because you are attempting to edit a field on the pod that is not editable.

![](https://img-c.udemycdn.com/redactor/raw/2019-05-30_14-46-21-89ea56fea6b993ee0ccff1625b13341e.PNG)

![](https://img-c.udemycdn.com/redactor/raw/2019-05-30_14-47-14-07b2638d1a72cb2d5b000c00971f6436.PNG)

A copy of the file with your changes is saved in a temporary location as shown above.

You can then delete the existing pod by running the command:

`kubectl delete pod webapp`

  

Then create a new pod with your changes using the temporary file

`kubectl create -f /tmp/kubectl-edit-ccvrq.yaml`

  

2. The second option is to extract the pod definition in YAML format to a file using the command

`kubectl get pod webapp -o yaml > my-new-pod.yaml`

Then make the changes to the exported file using an editor (vi editor). Save the changes

`vi my-new-pod.yaml`

Then delete the existing pod

`kubectl delete pod webapp`

Then create a new pod with the edited file

`kubectl create -f my-new-pod.yaml`

  

#### Edit Deployments

With Deployments you can easily edit any field/property of the POD template. Since the pod template is a child of the deployment specification,  with every change the deployment will automatically delete and create a new pod with the new changes. So if you are asked to edit a property of a POD part of a deployment you may do that simply by running the command

`kubectl edit deployment my-deployment`