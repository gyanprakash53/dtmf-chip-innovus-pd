# Stage 3 - Power planning (Lab 7-1, manual pp.48-57), from innovus.cmd5
source 00_import_design.tcl
loadFPlan dtmf_blocks.fp

# Core ring: Metal5 (top/bottom) + Metal6 (left/right), width 8, spacing 1, offset 1
setAddRingMode -ring_target default -extend_over_row 0 -ignore_rows 0 -avoid_short 0 \
    -skip_crossing_trunks none -stacked_via_top_layer Metal6 -stacked_via_bottom_layer Metal1 \
    -via_using_exact_crossover_size 1 -orthogonal_only true
addRing -nets {VDD VSS} -type core_rings -follow core \
    -layer {top Metal5 bottom Metal5 left Metal6 right Metal6} \
    -width {top 8 bottom 8 left 8 right 8} -spacing {top 1 bottom 1 left 1 right 1} \
    -offset {top 1 bottom 1 left 1 right 1} -center 0 -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None

# Block ring around the PLL (select the PLL instance first)
# selectInst DTMF_INST/PLLCLK_INST
addRing -nets {VDD VSS} -type block_rings -around selected \
    -layer {top Metal5 bottom Metal5 left Metal6 right Metal6} \
    -width {top 8 bottom 8 left 8 right 8} -spacing {top 1 bottom 1 left 1 right 1} \
    -offset {top 1 bottom 1 left 1 right 1} -center 0 -extend_corner {tl rb} -skip_side {bottom left} \
    -threshold 0 -jog_distance 0 -snap_wire_center_to_grid None

# Vertical Metal6 stripes, 100 um set-to-set
setAddStripeMode -stacked_via_top_layer Metal6 -stacked_via_bottom_layer Metal1 -orthogonal_only true \
    -allow_jog {padcore_ring block_ring} -spacing_type edge_to_edge
addStripe -nets {VSS VDD} -layer Metal6 -direction vertical -width 8 -spacing 1 \
    -set_to_set_distance 100 -start_from left -start_offset 100 -stop_offset 100 \
    -padcore_ring_top_layer_limit Metal6 -padcore_ring_bottom_layer_limit Metal1 \
    -block_ring_top_layer_limit Metal6 -block_ring_bottom_layer_limit Metal1

# Preplaced flop (R0 is illegal for this site, the tool flips it to MX)
placeInstance DTMF_INST/DIGIT_REG_INST/digit_out_reg_3 787.835 679.915 R0
dbSet [dbGet top.insts.name -p DTMF_INST/DIGIT_REG_INST/digit_out_reg_3].pstatus placed

# Global net connect (correct mapping: VSS net to VSS pin) and follow-pin rails on Metal1
globalNetConnect VDD -type pgpin -pin VDD -inst *
globalNetConnect VSS -type pgpin -pin VSS -inst *
setSrouteMode -viaConnectToShape {stripe}
sroute -connect {corePin} -layerChangeRange {Metal1(1) Metal6(6)} -blockPinTarget {nearestTarget} \
    -corePinTarget {firstAfterRowEnd} -allowJogging 1 -crossoverViaLayerRange {Metal1(1) Metal6(6)} \
    -nets {VSS VDD} -allowLayerChange 1 -targetViaLayerRange {Metal1(1) Metal6(6)}

saveDesign powerplaning1
