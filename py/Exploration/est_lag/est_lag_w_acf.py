from hundun.equations import Lorenz
from hundun.exploration import est_lag_w_acf

u_seq = Lorenz.get_u_seq(5000)

lag_list = est_lag_w_acf(u_seq, 150)  #, path_save_plot='../image/est_lag_w_acf.png')

print(lag_list)