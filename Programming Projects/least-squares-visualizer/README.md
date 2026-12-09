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

The program fits a straight line \(y = mx + c\) to a set of \((x,y)\) points using the **least squares method**.

For \(n\) points, the code builds the matrix equation

\[
A\mathbf{x} \approx \mathbf{b},
\qquad
A =
\begin{bmatrix}
1 & x_1 \\
1 & x_2 \\
\vdots & \vdots \\
1 & x_n
\end{bmatrix},
\qquad
\mathbf{x} =
\begin{bmatrix}
c \\
m
\end{bmatrix},
\qquad
\mathbf{b} =
\begin{bmatrix}
y_1 \\
y_2 \\
\vdots \\
y_n
\end{bmatrix}.
\]

The best-fit coefficients are found by solving

\[
\hat{\mathbf{x}}
=
\underset{\mathbf{x}}{\operatorname{argmin}}
\left\|A\mathbf{x}-\mathbf{b}\right\|_2.
\]

Here, \(\hat{\mathbf{x}} = \begin{bmatrix}c & m\end{bmatrix}^{T}\). The code then calculates the fitted values and residuals:

\[
\mathbf{P} = A\hat{\mathbf{x}},
\qquad
\mathbf{e} = \mathbf{b} - \mathbf{P}.
\]

Each residual is the vertical difference between an input point and the fitted line. The least squares solution chooses \(m\) and \(c\) to minimize the sum of squared residuals:

\[
\sum_{i=1}^{n} \left(y_i - (mx_i+c)\right)^2.
\]

The solver uses `numpy.linalg.lstsq` to compute the coefficients. In the returned equation, \(m\) is the slope and \(c\) is the \(y\)-intercept.
