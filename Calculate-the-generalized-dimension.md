Calculate the dimension of the strange attractor **directly**.   
The more data, the better the result, because the dimensions are estimated directly from the time series data.

* [`calc_dimension_capacity`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_capacity)
* [`calc_dimension_information`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_information)


## `calc_dimension_capacity`

![dev](https://img.shields.io/badge/in_dev_branch-blue)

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


## `calc_dimension_information`

![dev](https://img.shields.io/badge/in_dev_branch-blue)

Calculate the **information dimension** from the time series `u_seq`. It supports up to 3 dim.   

```python
from hundun.exploration import calc_dimension_information
```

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
from hundun.exploration import calc_dimension_information
from hundun.equations import Henon

u_seq = Henon.get_u_seq(5000000)

D_1 = calc_dimension_information(u_seq)
print(D_1)
```

```bash
1.2563193697371746
```

![img:dimension_information](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/dimension_information.png)
