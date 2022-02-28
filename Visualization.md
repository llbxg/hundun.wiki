Visualize time series data.

* [`show_recurrence_plot`]
* [`calc_recurrence_plot`]
* [`simple_threshold`]

## Recurrence Plot

### `show_recurrence_plot`

Create Recurrence Plot (RP) [] from time series data. This function displays the RP.   
Find the distance ![D] between two points on the orbit and draw according to the `rule`.
The drawing rule uses the simplest one ([`simple_threshold`]).

This can be changed. The `rule` just takes a matrix and returns the matrix. `*params` and `**kargs` are the arguments to the `rule`.

```python
from hundun.exploration import show_recurrence_plot
```

#### Parameters
* u_seq
* rule=simple_threshold
* cmap=False,
* path_save_plot=None
* *params
* **kargs

#### Returns
* recurrence_plot: `numpy.ndarray`

#### Example
##### sample 1
Here is the simplest example.

```python
from hundun.equations import Lorenz
from hundun.exploration import show_recurrence_plot

u_seq = Lorenz.get_u_seq(5000)
show_recurrence_plot(u_seq)
```

![img:show_recurrence_plot](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/show_recurrence_plot.png)


##### sample 2
Shows the function and result when the Rule is changed.

```python
from hundun.equations import Lorenz
from hundun.exploration import show_recurrence_plot
import numpy as np


def new_threshold(ds, func):
    if (d_max:=np.max(ds))!=0:
        pv = func(ds/d_max)*255
        return np.uint8(pv)
    return ds

u_seq = Lorenz.get_u_seq(5000)
show_recurrence_plot(u_seq, cmap=True, rule=new_threshold, func=np.log)
```

![img:show_recurrence_plot2](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/show_recurrence_plot2.png)

#### References
##### Recurrence Plots of Dynamical Systems
(1987) J.-P Eckmann and S. Oliffson Kamphorst and D Ruelle   
DOI: 10.1209/0295-5075/4/9/004

### `calc_recurrence_plot`

Unlike [`show_recurrence_plot`], it returns only RP.

```python
from hundun.exploration import calc_recurrence_plot
```

#### Parameters
* u_seq
* rule=simple_threshold
* *params
* **kargs

#### Returns
* recurrence_plot: `numpy.ndarray`


### `simple_threshold`
![dev]

When the distance ![D] is above the threshold value ![theta], it is 255, and when it is less than that, it is 0.   
It is implemented as follows.

```python
def simple_threshold(ds, theta=0.5):
    if (d_max:=_np.max(ds))!=0:
        pv = (ds/d_max>theta)*255
        return pv
    return ds
```

```python
from hundun.exploration import simple_threshold
```

[D]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+D%28i%2C+j%29
[theta]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Ctheta
[dev]: https://img.shields.io/badge/in_dev_branch-blue


[`show_recurrence_plot`]: https://github.com/llbxg/hundun/wiki/Visualization#show_recurrence_plot
[`calc_recurrence_plot`]: https://github.com/llbxg/hundun/wiki/Visualization#calc_recurrence_plot
[`simple_threshold`]: https://github.com/llbxg/hundun/wiki/Visualization#simple_threshold