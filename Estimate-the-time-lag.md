Estimate the time lag.

* `est_lag_w_acf`


### `est_lag_w_acf`
![dev]

Calculate the autocorrelation function [(`acf`)](https://github.com/llbxg/hundun/wiki/Exploration#acf) from the time series data. Finds a point where the autocorrelation function can be considered 0.

The time lag is determined based on Bartlett's formula [(`bartlett`)](https://github.com/llbxg/hundun/wiki/Exploration#bartlett). The value when it becomes smaller than B for the first time is adopted.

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
[17, 14, 12]
```

![img:est_lag_w_acf](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/est_lag_w_acf.png)


[dev]: https://img.shields.io/badge/in_dev_branch-blue