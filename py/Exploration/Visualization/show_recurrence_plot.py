from hundun.equations import Lorenz
from hundun.exploration import show_recurrence_plot

u_seq = Lorenz.get_u_seq(5000)
rp = show_recurrence_plot(u_seq, ) #path_save_plot='../image/show_recurrence_plot.png')
print(type(rp))