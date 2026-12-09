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

The math here is very straightforward

This program fits a straight line, `y = mx + c`, to a set of `(x, y)` points using the least squares method.

For each point, the fitted value is:

```text
predicted y = m × x + c

The code arranges the input points into a matrix equation:
A × coeffs ≈ b

A = [1  x₁]       coeffs = [c]       b = [y₁]
    [1  x₂]                [m]           [y₂]
    [⋮   ⋮ ]                              [⋮ ]
    [1  xₙ]                              [yₙ]

The fitted values and residuals are then calculated as:
P = A × coeffs
e = b - P

Each residual is the vertical difference between an observed y-value and the value predicted by the fitted line. The solver chooses the line that minimizes the sum of squared residuals.
