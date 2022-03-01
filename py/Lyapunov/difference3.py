from itertools import product

from hundun.equations.henon import Henon

from hundun import calc_les
from hundun.utils import Drawing


les_seq, les = calc_les(Henon, a=1.4, b=0.3)
print(les)

d = Drawing()
for i in range(2):
    d[0,0].plot(les_seq[:, i], zorder=10,
                label=rf'$\lambda_{i+1}$')
    d[0,0].axhline(les[i], zorder=1,
                   linestyle='dashed', color='black', linewidth=0.5)
# d.save('../image/calc_les-Henon0.png')
d.legend()
d.show()