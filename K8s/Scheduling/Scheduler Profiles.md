---
Documentation:
Lab:
---
Linked to: [[Custom Schedulers]]

Scheduling Queue -> PrioritySort (Plugin)
Filtering -> NodeResourcesFit (Plugin), NodeName, NodeUnschedulable (filter Unschedulable that is true), NodeResourceFit, TaintToleration, NodePorts, NodeAffinity
Scoring -> NodeResourcesFit (set score based on resources left after allocation), ImageLocality (High score to nodes that already has the container image),  TaintToleration, NodeAffinity
Binding -> DefaultBinder (plugin)

Highly extendable nature means we can write our own Plugins and plug in there... 
with extension points

AT each stage there is an ext point 

Sch qQueue - queueSort
Filtering - Fitler extension... and even more
SCoring - Score extension... and even more
Bidning - permit, preBind, bind, postBind... 


How can we change the default behavior of how these are called?
