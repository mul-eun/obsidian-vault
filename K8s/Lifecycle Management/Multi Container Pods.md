---
tags:
Documentation:
Lab:
---
Basically creating more containers in the same pod.
They can access the same volume storage too.

Just add a new container in the spec.containers[] because it's na array         

## Design Patterns

* co-located containers
* init-containers -- e.g. waits for DB to be ready before starting APP (Starts JOB, end JOBS, app starts)
* sidecar container -- e.g. setup and starts first, does its job, does not end run but runs through the lifecycle of the pod (main app starts after app), e.g. log shipper, scanner etc

Main diff between co-located and sidebar, there is no ability to define which container starts first or startup order. 


Init Containers
```bash
spec:
	containers:
	
```