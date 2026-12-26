---
aliases:
---
spec.containers.env.<vars> Key-Value pair possible, or configMap, or Secrets 

instead of -name value we use name: ValueFrom <configMapRefKey, secretKeyRef>

e.g. - name: APP_COLOR color: pink
