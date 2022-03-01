from hundun import Drawing
from hundun.equations import Logistic


u_seq = Logistic.get_u_seq(100)

d = Drawing()
d[0,0].plot(u_seq[:, 0])
d[0,0].set_axis_label('t', 'x')
# d.save('../image/logistic.png')
d.show()