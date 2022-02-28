Estimate the time lag.

* [`est_lag_w_acf`](https://github.com/llbxg/hundun/wiki/Estimate-the-time-lag#est_lag_w_acf)
* [`est_lag_w_mi`](https://github.com/llbxg/hundun/wiki/Estimate-the-time-lag#est_lag_w_mi)


### `est_lag_w_acf`
![dev]

Calculate **the autocorrelation function** ([`acf`]) from the time series data. Finds a point where the autocorrelation function can be considered 0.

The time lag is determined based on Bartlett's formula ([`bartlett`]). The value when it becomes smaller than B for the first time is adopted.

```python
from hundun.exploration import est_lag_w_acf
```

#### Parameters
* u_seq
* tau_max 
* alpha=0.95
* plot=True
* path_save_plot=None

#### Returns
* lag_list: `List[int]`

#### Example
Calculate the lag for each time series of the Lorenz equation. 
The adopted points are shown in red.

```python
from hundun.equations import Lorenz
from hundun.exploration import est_lag_w_acf


u_seq = Lorenz.get_u_seq(5000)
lag_list = est_lag_w_acf(u_seq, 150)

print(lag_list)
```

```bash
[16, 14, 12]
```

![img:est_lag_w_acf](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/est_lag_w_acf.png)


### `est_lag_w_mi`
![dev]

Estimate the time lag using **mutual information** ([`mutual_info`]).

The first local minimum is the time lag.

```python
from hundun.exploration import est_lag_w_mi
```

#### Parameters
* u_seq
* tau_max 
* plot=True
* path_save_plot=None

#### Returns
* lag_list: `List[int]`

#### Example

```python
from hundun.equations import Lorenz
from hundun.exploration import est_lag_w_mi


u_seq = Lorenz.get_u_seq(5000)
lag_list = est_lag_w_mi(u_seq, 150)

print(lag_list)
```

![img:est_lag_w_mi](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/est_lag_w_mi.png)


```bash
[15, 14, 15]
```

[dev]: https://img.shields.io/badge/in_dev_branch-blue

[`acf`]: https://github.com/llbxg/hundun/wiki/Exploration#acf
[`bartlett`]: https://github.com/llbxg/hundun/wiki/Exploration#bartlett
[`mutual_info`]: https://github.com/llbxg/hundun/wiki/Exploration#mutual_info