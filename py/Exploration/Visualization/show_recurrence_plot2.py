from hundun.equations import Lorenz
from hundun.exploration import show_recurrence_plot
import numpy as np

u_seq = Lorenz.get_u_seq(5000)

def new_threshold(ds, func):
    if (d_max:=np.max(ds))!=0:
        pv = func(ds/d_max)*255
        return np.uint8(pv)
    return ds

rp = show_recurrence_plot(u_seq, cmap=True, rule=new_threshold, func=np.log)  #, path_save_plot='../image/show_recurrence_plot2.png')
print(type(rp))