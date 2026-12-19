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
