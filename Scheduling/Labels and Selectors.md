---
tags:
  - labels
  - selectors
aliases:
Documentation: https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/
---

## Labels
It helps us add properties to an item
They are a standard method to groups things together

**metadata.labels.***

## Selector
It helps us filter these items

**spec.selector.*** 
**spec.selector.matchLabels.***


## Lab
https://app.kodekloud.com/learn/courses/udemy-labs-certified-kubernetes-administrator-with-practice-tests/module/8e4261a6-bac4-4dfe-82c5-0a1bb8c527da/lesson/b3ab7207-de2b-4cda-8d36-f8d974eec73d?utm_source=udemy&utm_medium=referral&utm_campaign=kubernetes

Learned from the lab:


-l, --selector='':
        Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l
        key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the
        specified label constraints.
