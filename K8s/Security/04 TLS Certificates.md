---
tags:
  - security
---
### Basics

Some documentation:
* https://en.wikipedia.org/wiki/Transport_Layer_Security
* https://www.cloudflare.com/learning/ssl/transport-layer-security-tls/?utm_source=chatgpt.com

#### Certificates
TLS Certificate make sure both identities are who they say they are and that connection is encrypted.

**Symmetric Encryption** - uses the same key to Encrypt/Decrypt there is a risk for someone also taking the key
**Asymmetric Encryption** - uses a pair of keys *(private, public)*; public encrypts; private decrypts

```bash
> ssh-keygen
id_rsa id_rsa.pub

cat ~/.ssh/authorized_keys <--- pub key(s)
```


### Certificate Authority
* Symantec
* GlobalSign
* DigiCert 

You make a Certificate Signing Request (CSR) to sent to the CA for signing. 
The CA **Validate Information** and then **Sign and Send Certificate** back.

The CA have a set of **(public, private)** KP. 
Public keys are in the browser by default (e.g.), help us check the CA Certificate.


### TLS In K8s
Who needs keys?
* kube-apiserver **(apiserver.crt, apiserver.key)**
* etcd server (**etcd-x-server.crt, etcd-x-server.key**)
* kubelet server

Us the user have the (**admin.crt, admin.key**), and the kube-scheduler has it's own client pair of keys (**scheduler.crt, scheduler.key**).
Another client is the kube controller-manager that needs (**controller-manager.crt, controller-manager.key**), so does the kube-proxy (**kube-proxy.crt, kube-proxy.key**)

We have client certs to connect to kube-apiserver and server certificates that authenticate kube-apiserver to the other services.

We need a CA with its own keys (**ca.crt, ca.key**).

#### Generating certificates
* easyrsa
* openssl
* cfssl

We're using OPENSSL. For the k8s CA we self-sign.
https://github.com/mmumshad/kubernetes-the-hard-way/tree/master/tools