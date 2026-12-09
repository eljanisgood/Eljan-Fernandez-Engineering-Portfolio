import pygame
import numpy as np


class Cartesian:
    def __init__(self, screen, scale=40):
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.default = np.array([self.width // 2, self.height // 2], dtype=float)
        self.origin = self.default.copy()
        self.scale = scale
        self.grid_color = (45, 45, 45)
        self.axis_color = (255, 255, 255)
        self.line_vector = None

    def draw(self):
        ox, oy = self.origin.astype(int)
        spacing = max(2, int(self.scale))

        for x in range(int(ox % spacing), self.width, spacing):
            pygame.draw.line(self.screen, self.grid_color, (x, 0), (x, self.height))
        for y in range(int(oy % spacing), self.height, spacing):
            pygame.draw.line(self.screen, self.grid_color, (0, y), (self.width, y))

        if 0 <= oy < self.height:
            pygame.draw.line(self.screen, self.axis_color, (0, oy), (self.width, oy), 2)
        if 0 <= ox < self.width:
            pygame.draw.line(self.screen, self.axis_color, (ox, 0), (ox, self.height), 2)

    def cartesian_to_pix(self, point):
        x, y = point
        return (
            int(self.origin[0] + x * self.scale),
            int(self.origin[1] - y * self.scale),
        )

    def pix_to_cartesian(self, point):
        x, y = point
        return (
            (x - self.origin[0]) / self.scale,
            (self.origin[1] - y) / self.scale,
        )

    def update_line(self, vector):
        self.line_vector = vector

    def enable_line_equation(self):
        if self.line_vector is None:
            return

        c = float(self.line_vector[0, 0])
        m = float(self.line_vector[1, 0])
        x_left = -self.origin[0] / self.scale
        x_right = (self.width - self.origin[0]) / self.scale
        y_left = c + m * x_left
        y_right = c + m * x_right
        p1 = self.cartesian_to_pix((x_left, y_left))
        p2 = self.cartesian_to_pix((x_right, y_right))
        pygame.draw.line(self.screen, (255, 255, 255), p1, p2, 2)

    def draw_points(self, points):
        radius = max(2, int(self.scale * 0.1))
        for point in points.values():
            pygame.draw.circle(self.screen, (255, 255, 255), self.cartesian_to_pix(point), radius)
