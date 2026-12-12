# Stage 7 - RC extraction, SDF and pre-CTS timing (Labs 12-1, 12-2, manual pp.91-96)
reset_parasitics
extractRC
write_sdf -view dtmf_view_setup -ideal_clock_network DTMF_CHIP.sdf

set_analysis_view -setup {dtmf_view_setup} -hold {dtmf_view_hold}
timeDesign -preCTS -pathReports -drvReports -slackReports -numPaths 50 -prefix DTMF_CHIP_preCTS -outDir timingReports
# Hold view (the lab step is `timeDesign -preCTS -hold`; in the session it was inspected through Timing Debug)
timeDesign -preCTS -hold -prefix DTMF_CHIP_preCTS -outDir timingReports
saveDesign preCTSopt.inn
