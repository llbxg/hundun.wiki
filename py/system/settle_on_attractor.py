from re import U
from hundun import Drawing
from hundun.equations import Lorenz


lorenz = Lorenz()
tu = lorenz.settle_on_attractor(notsave=False)
print(tu)

u_seq = lorenz.u_seq

d = Drawing(three=True)
d[0,0].plot(u_seq[:, 0], u_seq[:, 1], u_seq[:, 2],
            linewidth=0.5, color='gray')

for j, label in zip([0, -1], ['start', 'end']):
    d[0,0].scatter(u_seq[j, 0], u_seq[j, 1], u_seq[j, 2],
                   label=label, s=40)

d[0,0].legend()
# d.save('../image/settle_on_attractor.png')
d.show()
d.close()