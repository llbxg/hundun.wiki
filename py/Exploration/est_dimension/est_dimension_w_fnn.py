from hundun.equations import Lorenz
from hundun.exploration import est_dimension_w_fnn

import numpy as np

x_seq = np.load('./Exploration/est_dimension/lorenz_x.npy')  # Lorenz.get_u_seq(25000)[::5, 0]
D, percentages = est_dimension_w_fnn(x_seq, T=10)  #, path_save_plot='../image/est_dimension_w_fnn.png')
print(D)