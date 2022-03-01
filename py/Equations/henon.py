from hundun import Drawing
from hundun.equations import Henon

while True:
    henon = Henon.on_attractor()
    if not henon.inf:
        break

_, u_seq = henon.solve_n_times(5000)
d = Drawing()
d[0,0].scatter(u_seq[:, 0], u_seq[:, 1], s=1)
d[0,0].set_axis_label('x', 'y')
d[0,0].set_aspect('equal')
# d.save('../image/henon.png')
d.show()