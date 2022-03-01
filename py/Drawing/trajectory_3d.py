from hundun import Drawing
from hundun.equations import Lorenz

u_seq = Lorenz.get_u_seq(5000)
d, ani = Drawing.trajectory_3d(u_seq)
# ani.save('../image/trajectory_3d.gif', writer="pillow", fps=30, dpi=200)
d.show()
