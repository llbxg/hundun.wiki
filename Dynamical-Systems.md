You can create maps and equations by using `Difference` and `Differential` and analyze the created instance.

* [Systems](https://github.com/llbxg/hundun/wiki/Systems)
    * [Dynamical Systems](https://github.com/llbxg/hundun/wiki/Systems#dynamicalsystems)
    * [Difference Equation](https://github.com/llbxg/hundun/wiki/Systems#difference)
    * [Differential Equation](https://github.com/llbxg/hundun/wiki/Systems#differential)
* Utils
    * `Solver`
    * `RK4`
    * `Runge2`
    * `TU`

## Utils
* `Solver`
* `RK4`
* `Runge2`
* `TU`

### `Solver`

### `RK4`

### `Runge2`

### `TU`

It is a class that inherits `NamedTuple`. 
It has time `t` and variables `u`.

```python
class TU(_NamedTuple):
    t: float
    u: _np.ndarray
```