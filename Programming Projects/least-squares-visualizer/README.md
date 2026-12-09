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
