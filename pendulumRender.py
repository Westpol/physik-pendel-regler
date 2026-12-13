import pygame
import math
import copy

class PendulumRenderer:
    def __init__(self, width: int, height: int, length: int, ballRadius: int):
        self.width = width
        self.height = height
        self.length = length
        self.ballRadius = ballRadius
        self.panel = pygame.Surface((self.width, self.height))

    def render(self, angle: float, cartPos: float | int, scaling: int, debug_mode: bool = False, force: float = 0) -> pygame.Surface:
        self.panel.fill((50, 50, 50))      # reset screen

        cartPos += self.width // 2      # scale arguments to correct values
        angle += math.pi / 2
        angle *= -1

        x = math.cos(angle) * self.length + cartPos     # calculate pendulum end position
        y = math.sin(angle) * self.length + self.height // 2

        pygame.draw.rect(self.panel, (100, 100, 100), (100, self.height // 2 - 5, self.width - 200, 10))
        pygame.draw.rect(self.panel, (255, 0, 0), (cartPos - 40 // 2, self.height // 2 - 20 // 2, 40, 20), 0)   # draw cart

        if debug_mode:
            offset: int = 20
            magnitude: int = int(force * 4)  # 400 pixels for full force magnitude
            pygame.draw.line(self.panel, (0, 255, 0), (cartPos, self.height // 2 + offset), (cartPos + magnitude, self.height // 2 + offset), 3)

        pygame.draw.line(self.panel, (255, 255, 255), (cartPos, self.height // 2), (x, y), 2)   # draw pendulum
        pygame.draw.circle(self.panel, (255, 255, 255), (x, y), self.ballRadius)

        barHalfLength: int = (self.width - 200) // 2
        barHalfPos: int = self.width // 2
        barHalfHeight: int = self.height // 2

        iterator: int = 0

        pygame.draw.line(self.panel, (255, 255, 255), (barHalfPos, barHalfHeight + 25), (barHalfPos, barHalfHeight - 25), 5)

        while True:
            lineOffsets: int = scaling * iterator
            if lineOffsets >= barHalfLength:
                break
            pygame.draw.line(self.panel, (255, 255, 255), (barHalfPos + lineOffsets, barHalfHeight + 15), (barHalfPos + lineOffsets, barHalfHeight - 15), 5)
            pygame.draw.line(self.panel, (255, 255, 255), (barHalfPos - lineOffsets, barHalfHeight + 15), (barHalfPos - lineOffsets, barHalfHeight - 15), 5)
            iterator += 1

        return self.panel
