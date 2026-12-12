# Stage 1 - Import the design (Lab 5-1, manual pp.11-22)
# Variables mirror the Design Import form (dtmf.globals). Paths are relative to FPR/work.
set defHierChar /
set locv_inter_clock_use_worst_derate false
set init_lef_file        ../lef/all.lef
set init_verilog         {../verilog/dtmf_chip_ak.v ../verilog/stubs.v}
set init_top_cell        DTMF_CHIP
set init_pwr_net         VDD
set init_gnd_net         VSS
set init_mmmc_file       ./dtmf.view        ;# 2 analysis views: dtmf_view_setup (max libs) / dtmf_view_hold (min libs)
set init_io_file         dtmf.io
set init_oa_search_lib   {}
set delaycal_input_transition_delay 0.1ps
set fpIsMaxIoHeight      0
set timing_case_analysis_for_icg_propagation false
init_design

# Power/ground connections used by every later stage (power.tcl in the lab)
globalNetConnect VDD -type pgpin -pin VDD -inst *
globalNetConnect VSS -type pgpin -pin VSS -inst *
globalNetConnect VDD -type tiehi
globalNetConnect VSS -type tielo
