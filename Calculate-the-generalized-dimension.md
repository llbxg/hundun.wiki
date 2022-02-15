Calculate the dimension of the strange attractor directly.

## `calc_dimension_capacity`

```python
from hundun.exploration import calc_dimension_capacity
```

Calculate the **capacity dimension** from the time series `u_seq`. It supports up to 3 dim.   
A graph is displayed to confirm the validity of the calculation. If you want to turn off the display, give `plot=False`.

### Parameters
* u_seq
* depsilon=0.02
* base=7
* loop=250
* min_correlation=0.999
* scale_down=True
* batch_ave=10
* plot=True
* path_save_plot=None

### Returns
* dimension

### Example

```python
from hundun.exploration import calc_dimension_capacity
from hundun.equations import Lorenz

u_seq = Lorenz.get_u_seq(5000000)
D_0 = calc_dimension_capacity(u_seq)
print(D_0)
```

```bash
2.0432820987197617
```

![img:dimension_capacity](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/dimension_capacity.png)
