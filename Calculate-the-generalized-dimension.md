Calculate the dimension of the strange attractor **directly**.   

* [`calc_dimension_capacity`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_capacity)
* [`calc_dimension_information`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_information)
* [`calc_dimension_correlation`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_correlation)

## `calc_dimension_capacity` <a href='https://github.com/llbxg/hundun/blob/c0ac348f32df16e6158ef333b0e866323e27732d/hundun/exploration/_box3.py#L257'><img src='https://img.shields.io/badge/source-black'></a>

Calculate the **capacity dimension** from the time series `u_seq`. It supports up to 3 dim.   
The more data, the better the result, because the dimensions are estimated directly from the time series data.   
A graph is displayed to confirm the validity of the calculation. If you want to turn off the display, give `plot=False`.

Divide the space into a grid of length ![epsilon] and count the cells including the orbit. The total number for the length e is expressed as ![N]. Calculate the dimension ![D0] from the following formula.

![D_0=\lim_{\epsilon \to 0} \Biggl( \frac{\ln N(\epsilon)}{\ln \frac{1}{\epsilon}}\Biggr)](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+D_0%3D%5Clim_%7B%5Cepsilon+%5Cto+0%7D+%5CBiggl%28+%5Cfrac%7B%5Cln+N%28%5Cepsilon%29%7D%7B%5Cln+%5Cfrac%7B1%7D%7B%5Cepsilon%7D%7D%5CBiggr%29)

The correlation coefficient is calculated from the data for the batch size (`batch_ave`). 
Determine the dimension ![D0] using a maximum value greater than 0.999(`min_correlation`). 
The average value of ![N/1/epsilon] is used.

```python
from hundun.exploration import calc_dimension_capacity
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
from hundun.exploration import calc_dimension_capacity
from hundun.equations import Henon

u_seq = Henon.get_u_seq(5000000)
D_0 = calc_dimension_capacity(u_seq)
print(D_0)
```

```bash
1.2964621732044628
```

![img:dimension_capacity](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/dimension_capacity.png)


## `calc_dimension_information` <a href='https://github.com/llbxg/hundun/blob/c0ac348f32df16e6158ef333b0e866323e27732d/hundun/exploration/_box3.py#L270'><img src='https://img.shields.io/badge/source-black'></a>

Calculate the **information dimension** from the time series `u_seq`. It supports up to 3 dim.   
The more data, the better the result, because the dimensions are estimated directly from the time series data.   

The basics are the same as the capacity dimension. 
Calculate the entropy ![H] from the following formula, using the probability ![p_i] of appearing in cells divided by length ![epsilon].

![H(\epsilon) = - \sum p_i \log_2 p_i](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+H%28%5Cepsilon%29+%3D+-+%5Csum+p_i+%5Clog_2+p_i)

Calculate the dimension ![D1] from the formula using entropy ![H].

![D_1=\lim_{\epsilon \to 0} \Biggl( \frac{H(\epsilon)}{\log_2 \frac{1}{\epsilon}}\Biggr)](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+D_1%3D%5Clim_%7B%5Cepsilon+%5Cto+0%7D+%5CBiggl%28+%5Cfrac%7BH%28%5Cepsilon%29%7D%7B%5Clog_2+%5Cfrac%7B1%7D%7B%5Cepsilon%7D%7D%5CBiggr%29)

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
1.2562770961729863
```

![img:dimension_information](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/dimension_information.png)


## `calc_dimension_correlation` <a href='https://github.com/llbxg/hundun/blob/c0ac348f32df16e6158ef333b0e866323e27732d/hundun/exploration/_box3.py#L283'><img src='https://img.shields.io/badge/source-black'></a>


Calculate the **correlation dimension** from the time series `u_seq`. 
There are no dimensional restrictions.   
If the time series data is large, the calculation time will be **very long**.

These calculation methods are based on the calculation methods of Grassberger and Procaccia [[1], [2]].   

The correlation dimension (![D2]) is obtained by calculating the correlation integral ![C]. 

![C(\epsilon)=\frac{1}{N^2}\sum_{i, j}\theta(r-| x_i-x_j |)](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+C%28%5Cepsilon%29%3D%5Cfrac%7B1%7D%7BN%5E2%7D%5Csum_%7Bi%2C+j%7D%5Ctheta%28r-%7C+x_i-x_j+%7C%29)

![\theta(z) = \left\{
\begin{array}{ll}
1 & (z > 0)\\
0 & (z \leq 0)
\end{array}
\right.
](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+%5Ctheta%28z%29+%3D+%5Cleft%5C%7B%0A%5Cbegin%7Barray%7D%7Bll%7D%0A1+%26+%28z+%3E+0%29%5C%5C%0A0+%26+%28z+%5Cleq+0%29%0A%5Cend%7Barray%7D%0A%5Cright.%0A)

The correlation dimension ![D2] can be obtained from the following equation.

![D_2=\lim_{\epsilon \to 0} \Biggl( \frac{-\ln C(\epsilon)}{\ln \frac{1}{\epsilon}}\Biggr)](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+D_2%3D%5Clim_%7B%5Cepsilon+%5Cto+0%7D+%5CBiggl%28+%5Cfrac%7B-%5Cln+C%28%5Cepsilon%29%7D%7B%5Cln+%5Cfrac%7B1%7D%7B%5Cepsilon%7D%7D%5CBiggr%29)   

As shown below, ![C] behaves as a power of for small ![nu] :


![C(\epsilon) \propto \epsilon^\nu](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+C%28%5Cepsilon%29+%5Cpropto+%5Cepsilon%5E%5Cnu.)

The average value of the slope ![nu] when the correlation coefficient for each batch size (`batch_ave`) is 0.999 (`min_correlation`) or more is used.


```python
from hundun.exploration import calc_dimension_correlation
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
from hundun.exploration import calc_dimension_correlation
from hundun.equations import Henon

u_seq = Lorenz.get_u_seq(10000)
D_2 = calc_dimension_correlation(u_seq)
print(D_2)
```

```bash
1.200657092034414
```

![img:dimension_correlation](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/dimension_correlation.png)

### reference

#### 1. Measuring the strangeness of strange attractors
(1983) Peter Grassberger and Itamar Procaccia   
DOI: 10.1016/0167-2789(83)90298-1

#### 2. Characterization of Strange Attractors
(1983) Peter Grassberger and Itamar Procaccia   
DOI: 10.1103/PhysRevLett.50.346


## `calc_correlation_dimension_w_gp`

It will not be available after version `0.2`. Use [`calc_dimension_correlation`](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_correlation) instead.


[epsilon]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Cepsilon
[N]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+N%28%5Cepsilon%29
[H]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+H%28%5Cepsilon%29
[C]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+C%28%5Cepsilon%29
[N/1/epsilon]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Cfrac%7B%5Cln+N%28%5Cepsilon%29%7D%7B%5Cln+%5Cfrac%7B1%7D%7B%5Cepsilon%7D%7D
[D0]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+D_0
[D1]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+D_1
[D2]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+D_2

[nu]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Cnu
[p_i]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+p_i

[1]: https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#1-measuring-the-strangeness-of-strange-attractors

[2]: https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#2-characterization-of-strange-attractors