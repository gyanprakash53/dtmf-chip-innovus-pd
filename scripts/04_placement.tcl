# Stage 5 - Placement with scan reordering (Lab 10-1, manual pp.74-80), from innovus.cmd7
source 00_import_design.tcl
loadFPlan dtmf.fp
defIn scan_input.def
specifyScanChain scan1 -start IOPADS_INST/Pscanin1ip/C -stop IOPADS_INST/Pscanout1op/I
specifyScanChain scan2 -start IOPADS_INST/Pscanin2ip/C -stop IOPADS_INST/Pscanout2op/I

place_opt_design

defOutBySection -noNets -noComps -scanChains scan.def
scanTrace
saveDesign placeOpt.inn
