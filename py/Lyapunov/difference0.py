import math

from hundun import calc_les
from hundun.equations import Logistic
from hundun.utils import Drawing


les_seq, le = calc_les(Logistic, N=1000, a=4)
print(le)

d = Drawing()
d[0,0].plot(les_seq[:, 0])
d[0,0].axhline(math.log(2), color='red')
d[0,0].set_xlim(0, 999)
d[0,0].set_ylim(0.6, 0.8)
# d.save('../image/calc_les-Logistic0.png')
d.show()