from hundun import calc_les, Drawing
from hundun.equations import Lorenz


class Lorenz_No_Jacobian(Lorenz):
    def jacobian(self):
        return None


u0 = Lorenz.on_attractor().u

d = Drawing(1, 2)
for j, system in enumerate([Lorenz, Lorenz_No_Jacobian]):
    les_seq, les = calc_les(system, u0=u0)
    print(les)
    for i, le in enumerate(les):
        p, = d[0, j].plot(les_seq[:, i],
                          label=fr'$\lambda_{i+1}=$ {le:>+8.3f}')

    d[0,j].legend(loc='center right')
    d[0,j].set_axis_label('step', r'\lambda')
    d[0,j].set_ylim(-16, 3)
    d[0,j].set_title(f"{'w' if j==0 else 'w/o'} Jacobian Matrix")
# d.save('../image/calc_les-Lorenz.png')
d.show()
