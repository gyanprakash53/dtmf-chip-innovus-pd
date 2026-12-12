# Stage 6 - Early global route (Lab 10-2, manual pp.81-88)
setDesignMode -bottomRoutingLayer 2 -topRoutingLayer 4
setRouteMode -earlyGlobalHonorMsvRouteConstraint false -earlyGlobalRoutePartitionPinGuide true
earlyGlobalRoute
saveDesign earlyGlobalrouted.inn
saveDesign pr.inn
