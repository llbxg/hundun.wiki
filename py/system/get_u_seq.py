from hundun import Drawing
from hundun.equations import Lorenz


u_seq = Lorenz.get_u_seq(1000)

d = Drawing(3, 1)

for i, axis in enumerate(['x', 'y', 'z']):
    d[i,0].plot(u_seq[:, i])
    d[i,0].set_axis_label('step', axis)
# d.save('../image/get_u_seq.png')
d.show()
d.close()