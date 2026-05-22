import matplotlib
matplotlib.use('Agg')
import sea_level_predictor
from unittest import main

sea_level_predictor.draw_plot()
print("Chart saved: sea_level_plot.png")

main(module='test_module', exit=False, verbosity=2)
