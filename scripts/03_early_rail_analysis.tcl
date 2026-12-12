# Stage 4 - Early static rail analysis (Lab 7-1, manual pp.58-69), from innovus.cmd6
source 00_import_design.tcl
loadFPlan dtmf_power.fp            ;# provided floorplan: macros and IO only, standard cells unplaced

# Power analysis -> average currents
set_power_analysis_mode -reset
set_power_analysis_mode -method static -analysis_view dtmf_view_setup -corner max \
    -create_binary_db true -write_static_currents true -honor_negative_energy true -ignore_control_signals true
set_power_output_dir ./run1
set_default_switching_activity -input_activity 0.2 -period 10.0ns
report_power -rail_analysis_format VS -outfile ./run1/DTMF_CHIP.rpt

# Rail analysis: 0.9 V supply, 0.81 V threshold (10 % budget), pad voltage sources from DTMF_CHIP.pp
set_rail_analysis_mode -method era_static -accuracy xd -analysis_view dtmf_view_setup \
    -extraction_tech_file ../QRC/t018s6mm.tch -vsrc_search_distance 50 -ignore_shorts false
create_power_pads -net VDD -auto_fetch
create_power_pads -net VDD -vsrc_file DTMF_CHIP.pp
set_pg_nets -net VDD -voltage 0.9 -threshold 0.81
set_power_data -reset
set_power_data -format current -scale 1 run1/static_VDD.ptiavg
set_power_pads -net VDD -format xy -file DTMF_CHIP.pp
analyze_rail -type net -results_directory ./run1 VDD

# View the result (manual p.68): ir drop plot
read_power_rail_results
set_power_rail_display -plot ir
saveDesign floorplan.inn
