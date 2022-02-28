* [Calculate the generalized dimension](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension)
    * [Capacity Dimension](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_capacity)
    * [Information Dimension](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_information)
    * [Correlation Dimension](https://github.com/llbxg/hundun/wiki/Calculate-the-generalized-dimension#calc_dimension_correlation)
* [Estimate the acceptable minimum embedding dimension](https://github.com/llbxg/hundun/wiki/Estimate-the-acceptable-minimum-embedding-dimension)
    * [False Nearest Neighbors Algorithm](https://github.com/llbxg/hundun/wiki/Estimate-the-acceptable-minimum-embedding-dimension#est_dimension_w_fnn)
    * [Averaged False Neighbors Algorithm](https://github.com/llbxg/hundun/wiki/Estimate-the-acceptable-minimum-embedding-dimension#est_dimension_w_afn)
    * [Wayland Algorithm](https://github.com/llbxg/hundun/wiki/Estimate-the-acceptable-minimum-embedding-dimension#est_dimension_w_wayland)
* [Utils](https://github.com/llbxg/hundun/wiki/Exploration#utils)
    * [Embedding](https://github.com/llbxg/hundun/wiki/Exploration#embedding)
    * [The autocorrelation function](https://github.com/llbxg/hundun/wiki/Exploration#the-autocorrelation-function)

<br>

## Utils

### `embedding`

Generate a time series using the embedding dimension `D` and the time lag `L`.   
Embedding uses the delayed coordinate system shown below.

![\mathbf{x}(t)=(x(t), x(t+T), ..., x(t+(D-1)T))](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+%5Cmathbf%7Bx%7D%28t%29%3D%28x%28t%29%2C+x%28t%2BT%29%2C+...%2C+x%28t%2B%28D-1%29T%29%29)

```python
from hundun import embedding
# ok -> from hundun.exploration import embedding
```

#### Parameters
* u_seq
* T
* D

#### Returns
* e_seq

#### Example

An example is shown using x in the three-dimensional time series (x, y, z) obtained from the Lorenz equation.   
Fix it at `D=3` and draw while shifting `T` by 3.

```python
from hundun import Drawing
from hundun.equations import Lorenz
from hundun.exploration import embedding

x_seq = Lorenz.get_u_seq(5000)[:, 0]

d = Drawing(2, v:=4, three=True)
for i in range(8):
    s, T = divmod(i, v), i*3+1
    e_seq = embedding(x_seq, T, 3)  # <- here
    d[s].set_title(f'$T={T}$')
    d[s].plot(e_seq[:, 0], e_seq[:, 1], e_seq[:, 2])
d.show()
```

![]()
![img:embedding_T](https://raw.githubusercontent.com/wiki/llbxg/hundun/image/embedding_T.png)


### `acf`

Calculate the autocorrelation function from the time series data.   

The autocovariance function ![gamma] is calculated from the following formula. 

![\gamma(\tau)=\frac{1}{N-\tau}\sum_{t=0}^{N-1-\tau}( x(t) - \bar{x} )( x(t+\tau) - \bar{x} )](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+%5Cgamma%28%5Ctau%29%3D%5Cfrac%7B1%7D%7BN-%5Ctau%7D%5Csum_%7Bt%3D0%7D%5E%7BN-1-%5Ctau%7D%28+x%28t%29+-+%5Cbar%7Bx%7D+%29%28+x%28t%2B%5Ctau%29+-+%5Cbar%7Bx%7D+%29)

The autocorrelation function ![rho] is estimated as follows.

![\rho(\tau)=\frac{\gamma(\tau)}{\gamma(0)}](https://render.githubusercontent.com/render/math?math=%5Clarge+%5Cdisplaystyle+%5Crho%28%5Ctau%29%3D%5Cfrac%7B%5Cgamma%28%5Ctau%29%7D%7B%5Cgamma%280%29%7D)

```python
from hundun.exploration import acf
```

#### Parameters
* u_seq 
* tau

#### Returns
* rho_seq_list: `List[numpy.ndarray]`


[gamma]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Cgamma%28%5Ctau%29
[rho]: https://render.githubusercontent.com/render/math?math=%5Ctextstyle+%5Crho%28%5Ctau%29