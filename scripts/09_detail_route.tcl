# Stage 10 - Detail routing and post-route optimisation (Lab 15-1, manual pp.114-122), from innovus.cmd10
restoreDesign postCTSopt.inv.dat DTMF_CHIP

# Shielding and spacing attributes (pp.114-115)
setAttribute -net DTMF_INST/TDSP_CORE_INST/read_data -shield_net VDD
setAttribute -net DTMF_INST/clk -preferred_extra_space 2   ;# failed in the session: net name not found

setDesignMode -topRoutingLayer 6 -bottomRoutingLayer 1

# Pass 1: route only the shielded net, timing and SI driven
setNanoRouteMode -routeSelectedNetOnly 1 -routeWithTimingDriven true -routeWithSiDriven true \
    -drouteFixAntenna 1 -drouteEndIteration 1
# (select the net in the GUI first)
routeDesign -globalDetail

# Pass 2: all other nets, multi-cut vias at medium effort
setNanoRouteMode -routeSelectedNetOnly 0 -routeWithTimingDriven true -routeWithSiDriven true \
    -drouteUseMultiCutViaEffort medium -droutePostRouteSpreadWire 1 -drouteEndIteration 1 \
    -drouteFixAntenna 0          ;# session value; set to 1 (and add diodes) to fix the 36 antenna violations
routeDesign -globalDetail

# Post-route timing with on-chip variation
setAnalysisMode -analysisType onChipVariation
timeDesign -postRoute
timeDesign -postRoute -hold
optDesign -postRoute -setup -hold
saveDesign DTMF_detailrouted.inv
