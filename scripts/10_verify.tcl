# Stage 11 - Physical verification exercises (Lab 18-1, manual pp.147-154), from VERIFY/innovus.cmd
# NOTE: this lab runs on the course test design tdsp_core (FPR/work/VERIFY), not on DTMF_CHIP.
set init_design_settop 0
set init_lef_file verify.lef
set init_verilog tdsp_core.v
set init_mmmc_file verify.view
set init_oa_search_lib {}
init_design
defIn tdsp_core_routed.def

verify_drc                                       ;# first run reports up to 1000 violations (default cap)
clearDrc
verifyConnectivity -type all -geomLoop -error 1000 -warning 50
# ... select and delete the loop segments of net EXECUTE_INST/n_4074 in the GUI, then:
verifyConnectivity -geomLoop
# zoom to the Metal4 influence-rule area, then:
clearDrc
verify_drc -view_window

# Same checks to run on the DTMF_CHIP route (open item):
# verify_drc ; verifyConnectivity -type all ; verifyProcessAntenna
