# Least Squares Visualization

A small Pygame project that plots points, computes a least-squares line, and lets you pan and zoom the coordinate plane.

## Run it

1. Install Python.
2. Install the dependencies: `python -m pip install -r requirements.txt`
3. Run: `python main.py`

## Controls

- Left click: add a point
- Middle mouse button: hold and drag to pan
- Mouse wheel: zoom toward the cursor

The best-fit line is calculated from the points and eased toward the latest fit for a smooth visual transition. The solver needs at least two points before it can draw a line.

## Math

The program fits a straight line, `y = mx + c`, to a set of `(x, y)` points using the least squares method.

For each point, the line predicts a y-value:

```text
predicted y = m * x + c
```

The input points are arranged as a matrix equation:

```text
A * coeffs ≈ b

A = [1  x₁]       coeffs = [c]       b = [y₁]
    [1  x₂]                [m]           [y₂]
    [⋮   ⋮ ]                              [⋮ ]
    [1  xₙ]                              [yₙ]
```

Here, `A` contains a column of ones and the x-coordinates, `b` contains the y-coordinates, and `coeffs` contains the intercept `c` and slope `m`. The program uses `numpy.linalg.lstsq(A, b, rcond=None)` to find the coefficients that best fit the points.

The fitted values and residuals are:

```text
P = A * coeffs
e = b - P
```

Each residual is the vertical difference between an observed y-value and the value predicted by the fitted line. The solver chooses the line that minimizes the sum of squared residuals:

```text
(y₁ - predicted_y₁)² + (y₂ - predicted_y₂)² + ... + (yₙ - predicted_yₙ)²
```

In the displayed line equation, `m` is the slope and `c` is the y-intercept.

## Custom Cartesian Plane

I also built a custom Cartesian plane for this project to display the coordinate grid, plot points, and support panning and zooming. I plan to develop an improved version of this plane for my upcoming Python 2D simulation and graphing program.
