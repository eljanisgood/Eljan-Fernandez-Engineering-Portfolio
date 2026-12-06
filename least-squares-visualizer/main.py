import sys
import pygame
import numpy as np

from CartesianModule import Cartesian


class LeastSquareSolver:
    """Fit y = mx + c to an (n, 2) array of x/y points."""

    def __init__(self, matrix=None):
        self.x = None
        self.P = None
        self.e = None
        self.matrix = np.empty((0, 2)) if matrix is None else np.asarray(matrix, dtype=float)

        if self.matrix.size == 0 or self.matrix.shape[0] < 2:
            return

        self.mo, self.no = self.matrix.shape
        if self.no != 2:
            raise ValueError("Expected a matrix with x and y columns.")

        A = np.column_stack((np.ones(self.mo), self.matrix[:, 0]))
        b = self.matrix[:, 1].reshape(-1, 1)

        try:
            self.x = np.linalg.lstsq(A, b, rcond=None)[0]
            self.P = A @ self.x
            self.e = b - self.P
        except np.linalg.LinAlgError:
            pass

    @property
    def closest_line_formed(self):
        if self.x is None:
            return "Add at least two points"
        c, m = self.x[:, 0]
        return f"y = {m:.3f}x + {c:.3f}"


class Points:
    def __init__(self):
        self.points = {}

    def create(self, position):
        self.points[len(self.points)] = tuple(position)

    @property
    def matrix(self):
        return np.array(list(self.points.values()), dtype=float).reshape(-1, 2)


def run_game():
    pygame.init()
    size = (1440, 800)
    screen = pygame.display.set_mode(size)
    pygame.display.set_caption("Least Squares Visualization")
    clock = pygame.time.Clock()

    points = Points()
    plane = Cartesian(screen, 20)
    line = None
    font = pygame.font.SysFont(None, 26)
    running = True
    scrolling = False

    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    points.create(plane.pix_to_cartesian(event.pos))
                elif event.button == 2:
                    scrolling = True
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 2:
                scrolling = False
            elif event.type == pygame.MOUSEMOTION and scrolling:
                plane.origin += np.array(event.rel)
            elif event.type == pygame.MOUSEWHEEL:
                mouse_pos = np.array(pygame.mouse.get_pos())
                coord_under_mouse = plane.pix_to_cartesian(mouse_pos)
                plane.scale = max(2, plane.scale + (1 if event.y > 0 else -1))
                new_pos = np.array(plane.cartesian_to_pix(coord_under_mouse))
                plane.origin += mouse_pos - new_pos

        solver = LeastSquareSolver(points.matrix)
        target = solver.x
        if target is not None:
            if line is None:
                line = target.copy()
            else:
                # Frame-rate-independent smoothing toward the latest fit.
                alpha = 1.0 - np.exp(-8.0 * dt)
                line += alpha * (target - line)
            plane.update_line(line)
        else:
            line = None
            plane.update_line(None)

        screen.fill((0, 0, 0))
        plane.draw()
        plane.draw_points(points.points)
        plane.enable_line_equation()

        label = font.render(solver.closest_line_formed, True, (255, 255, 255))
        screen.blit(label, (16, 14))
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    run_game()
