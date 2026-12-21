* every pod has spec.nodeName (optional, not set by default)
* if you specify e.g. **spec.nodeName: node02** scheduler identifies which pod does not have a nodeName 
	* it binds the node name to the pod
* if pods do not have a scheduler they'll remain in a **PENDING** state
* it can only be specified at **creation time**

Lab:
https://app.kodekloud.com/learn/course/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/4a3385a4-be8f-4860-a62a-f228f9fb6dfe?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes
