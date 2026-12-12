# Stage 2 - Floorplan (Labs 5-2 .. 5-7 and 7-1 Floorplanning, manual pp.23-47)
# Commands below are the ones recorded in innovus.cmd4. Interactive moves (flip / rotate of the RAMs,
# module-guide moves) were done in the GUI and are summarised as comments.
source 00_import_design.tcl

# Lab 5-5: core sized from aspect ratio 0.99 and 70.26 % utilisation, 100 um core-to-IO margins
setIoFlowFlag 0
floorPlan -site tsm3site -r 0.990044198402 0.702552 100 100 100 100

# Lab 5-7: netlist sanity check
checkDesign -netlist

# Lab 7-1: macro placement. Interactive: flipOrRotateObject -rotate R90 / -flip MX on the RAMs and ROM.
deleteAllFPObjects
create_relative_floorplan -place DTMF_INST/ARB_INST/ROM_512x16_0_INST \
    -ref_type core_boundary -horizontal_edge_separate {1 -40 1} -vertical_edge_separate {0 -10 0}

# Start from the provided macro placement, then add halo and routing blockages
loadFPlan dtmf_blocks.fp
addHaloToBlock {30 30 30 30} -fromInstBox DTMF_INST/PLLCLK_INST
createRouteBlk -box 1007.65200 815.32500 1022.30750 878.83250
createRouteBlk -box 782.93250 895.93050 1032.07800 920.35650
createRouteBlk -box 1046.73350 695.63750 1061.38900 702.96500
saveFPlan dtmf_fp.fp

# Placement blockages created after the save (explored interactively; re-save if you want to keep them)
# createPlaceBlockage -box 913.18500 465.31500 936.85050 526.16850 -type hard
# createPlaceBlockage -box 615.67850 556.59550 690.05500 624.21050 -type hard
# createPlaceBlockage -box 422.97550 891.29000 483.82900 1050.18600 -type hard
# createPlaceBlockage -box 439.87950 955.52450 450.02150 979.19000 -type hard
