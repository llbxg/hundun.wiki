Some equations have already been defined.

* [`Lorenz`]
* [`Henon`]
* [`Logistic`]

## `Lorenz`
### `__init__`

`Lorenz` is a class that inherits from `Differential`.   

![\begin{array}{l}
    \dot{x}=s (y-x) \\
    \dot{y}=rx - y - xz \\
    \dot{z}=xy - bz
\end{array}](https://render.githubusercontent.com/render/math?math=%5CLarge+%5Cdisplaystyle+%5Cbegin%7Barray%7D%7Bl%7D%0A++++%5Cdot%7Bx%7D%3Ds+%28y-x%29+%5C%5C%0A++++%5Cdot%7By%7D%3Drx+-+y+-+xz+%5C%5C%0A++++%5Cdot%7Bz%7D%3Dxy+-+bz%0A%5Cend%7Barray%7D)

```python
from hundun.equations import Lorenz
```
#### Parameters
* s=10 
* r=28
* b=8/3

#### self
* self.dim=3

#### Example

```python
from hundun import Drawing
from hundun.equations import Lorenz

u_seq = Lorenz.get_u_seq(5000)

d, ani = Drawing.trajectory_3d(u_seq)
d.show()
```

![img:Lorenz](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/trajectory_3d.gif)


#### References
##### Deterministic Nonperiodic Flow
(1963) Edward N. Lorenz   
DOI: 10.1175/1520-0469(1963)020<0130:DNF>2.0.CO;2   



<br>

## `Henon`
### `__inti__`

![\begin{array}{l}
    x_{t+1}=y_t +1-ax_t^2 \\
    y_{t+1}=bx_t
\end{array}](https://render.githubusercontent.com/render/math?math=%5CLarge+%5Cdisplaystyle+%5Cbegin%7Barray%7D%7Bl%7D%0A++++x_%7Bt%2B1%7D%3Dy_t+%2B1-ax_t%5E2+%5C%5C%0A++++y_%7Bt%2B1%7D%3Dbx_t%0A%5Cend%7Barray%7D)


```python
from hundun.equations import Henon
```

#### Parameters
* a=1.4 
* b=0.3

#### self
* self.dim=2

#### Example

Since Henon map has **a basin of attraction**, it is very important to select the initial value. 
You can check if it is in orbit by using `.inf`.

```python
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
d.show()
```


![img:henon](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/henon.png)


#### References
##### A two-dimensional mapping with a strange attractor
(1976) M. Hénon   
DOI: 10.1007/BF01608556   


<br>

## `Logistic`
![x_{t+1}=ax_t(1-x_t)](https://render.githubusercontent.com/render/math?math=%5CLarge+%5Cdisplaystyle+x_%7Bt%2B1%7D%3Dax_t%281-x_t%29)   


```python
from hundun.equations import Logistic
```

#### Parameters
* a=4.0 

#### self
* self.dim=1

#### Example

```python
from hundun import Drawing
from hundun.equations import Logistic


u_seq = Logistic.get_u_seq(100)

d = Drawing()
d[0,0].plot(u_seq[:, 0])
d[0,0].set_axis_label('t', 'x')
d.show()
```

![img:logistic](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/logistic.png)


#### References
##### Simple mathematical models with very complicated dynamics
(1976) Robert M. May   
DOI: 10.1038/261459a0   

[`Lorenz`]: https://github.com/llbxg/hundun/wiki/Equations#lorenz
[`Henon`]: https://github.com/llbxg/hundun/wiki/Equations#henon
[`Logistic`]: https://github.com/llbxg/hundun/wiki/Equations#logistic