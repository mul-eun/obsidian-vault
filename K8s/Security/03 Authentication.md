---
tags:
  - security
  - needsRefinement
---
### Securing access to the cluster
e.g. users **Admin**, **Developer**, **End User**, **Bots**

Users: 
- Admin
- Developer
Service Accounts:
* Bots

K8s can create and manage SVCs. It cannot do the same for users.
All access is managed by the [[kube-apiserver]].

### Auth mechanisms
1. Static Token File
2. Certificates
3. Identity Services (LDAP, Kerberos)

#### Static Token File (Not Recommended)
```bash
user-token-details.csv
---
<token>,<user>,<group>
```
