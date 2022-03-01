import math

from hundun import calc_les
from hundun.equations import Logistic
from hundun.utils import Drawing


a_list, le_list = [], []
for i in range(L:=400+1):
    a = i*0.01
    _, le = calc_les(Logistic, N=500, a=a)
    le_list.append(le)
    a_list.append(a)

d = Drawing()
d[0,0].plot(a_list, le_list)

options = {'linewidth':0.5, 'linestyle':'dashed'}
d[0,0].axhline(0, color='black', **options)
d[0,0].axhline(math.log(2), color='red', label=r"$\ln2$", **options)

d[0,0].legend(loc='lower right')
d[0,0].set_axis_label('a', r'\lambda')
d[0,0].set_ylim(-4, 1)
d[0,0].set_xlim(0, 4)
# d.save('../image/calc_les-Logistic.png')
d.show()