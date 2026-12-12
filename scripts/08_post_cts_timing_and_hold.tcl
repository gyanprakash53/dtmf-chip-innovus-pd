# Stage 9 - Post-CTS timing and hold fixing (Lab 14-1, manual pp.109-110)
timeDesign -postCTS
timeDesign -postCTS -hold
optDesign -postCTS -hold
# Session also ran:  optDesign -postCTS -setup   (this removed hold buffers, see docs/09)
# Recommended order for a clean result: setup first, then hold, then a final hold check
# optDesign -postCTS -setup
# optDesign -postCTS -hold
# timeDesign -postCTS -hold
saveDesign postCTSopt.inv
