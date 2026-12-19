# Electric Network Visualizer
An experimental 2D electrical circuit simulator developed using Python, Pygame, and NumPy

## Mathematical Foundation

### Circuit Analysis

The circuit is represented as a mathematical graph consisting of nodes and edges. An incidence matrix $A$ describes their connectivity, while a diagonal conductance matrix $C$ represents electrical conductance.

The system is governed by:

$$A^TCAx=A^TCb-f$$

Where:

- $A$ — Grounded incidence matrix
- $C$ — Conductance matrix
- $x$ — Node voltages
- $b$ — Applied voltage sources
- $f$ — External nodal currents

The system is solved using **Cholesky decomposition**, with Kirchhoff's Current Law used to verify the numerical solution.

## Numerical Example

Consider a simple electrical circuit consisting of a 12 V source and two resistors connected in series.

```text
        R1 = 2Ω
   N1 ──/\/\/── N2
   │             │
  12V         R2 = 3Ω
   │             │
   └──── N3 ─────┘
        Ground
```

### 1. Incidence Matrix

The circuit topology is represented by:

$$
A=\begin{bmatrix}
1&0&-1\\
-1&1&0\\
0&-1&1
\end{bmatrix}
$$

Grounding the third node reduces the matrix to:

$$
A_r=\begin{bmatrix}
1&0\\
-1&1\\
0&-1
\end{bmatrix}
$$

### 2. Conductance Matrix

The conductance matrix is constructed using the reciprocal of each branch resistance.

$$
C = \begin{bmatrix}
1 & 0 & 0 \\
0 & \frac{1}{2} & 0 \\
0 & 0 & \frac{1}{3}
\end{bmatrix}
$$

The applied voltage source vector is:

$$
b = \begin{bmatrix}
12 \\
0 \\
0
\end{bmatrix}
$$

The current implementation assigns a default resistance of 1 Ω to the voltage source branch.

The current implementation assigns a default resistance of 1 Ω to the voltage source branch.

### 3. Fundamental Equation

Assuming no external nodal current injection:

$$
A_r^TCA_rx=A_r^TCb
$$

Substituting the matrices:

```math
\begin{bmatrix}
\frac{3}{2} & -\frac{1}{2} \\
-\frac{1}{2} & \frac{5}{6}
\end{bmatrix}
\begin{bmatrix}
V_1 \\
V_2
\end{bmatrix}
=
\begin{bmatrix}
12 \\
0
\end{bmatrix}
```
### 4. Cholesky Decomposition

The system is solved through the factorization:

$$K=LL^T$$

Followed by forward and backward substitution:

$$Lz=r$$

$$L^Tx=z$$

### 5. Results

The calculated nodal voltage vector is:

$$
x = \begin{bmatrix}
10 \\
6
\end{bmatrix}
\text{ V}
$$

Node 3 is grounded at 0 V.

The edge currents are calculated using:

$$
y = C(b-A_rx)
$$

$$
y = \begin{bmatrix}
2 \\
2 \\
2
\end{bmatrix}
\text{ A}
$$

Kirchhoff's Current Law is verified by evaluating the residual:

$$
\left\|A_r^Ty\right\|_2 = 0
$$


### Limitations

This implementation is an educational prototype intended to demonstrate applied linear algebra. Ideal voltage sources, zero-resistance wires, and arbitrary circuit configurations are not yet fully supported.

### Vector Spaces and Orthogonality

Edge selection is implemented experimentally using vector projections in $\mathbb{R}^2$.

Given an edge vector $w$ and a mouse displacement vector $v$, the orthogonal residual is calculated as:

$$e=w-\frac{w^Tv}{v^Tv}v$$

By definition:

$$v^Te=0$$

The magnitude of the residual is used as a threshold for detecting mouse clicks near an edge.

Although this is not the most reliable method for line-segment selection, it serves as a valuable exercise in vector projections, orthogonality, inner products, and geometric interpretation.

## Project Purpose

This project is primarily an educational exploration of applied linear algebra rather than a production-ready circuit simulator. Its objective is to bridge mathematical theory with practical computational implementation.
