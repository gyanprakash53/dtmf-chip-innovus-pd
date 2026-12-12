# Stage 8 - Clock tree synthesis (Lab 14-1, manual pp.99-110)
set_ccopt_property buffer_cells   [list CLKBUFX1 CLKBUFX12 CLKBUFX16 CLKBUFX2 CLKBUFX20 CLKBUFX3 CLKBUFX4 CLKBUFX8 CLKBUFXL]
set_ccopt_property inverter_cells [list CLKINVX1 CLKINVX12 CLKINVX16 CLKINVX2 CLKINVX20 CLKINVX3 CLKINVX4 CLKINVX8 CLKINVXL]
create_ccopt_clock_tree_spec -file dtmf_clk.spec
clock_opt_design
# GUI: Clock > CCOpt Clock Tree Debugger (ctd_win)
