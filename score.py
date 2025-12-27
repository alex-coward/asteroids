import pygame

class Score:
    def __init__(self, font, pos=(10, 10), color=(255, 255, 255)):
        self.value = 0
        self.font = font
        self.color = color
        self.pos = pos

    def add(self, amount=1):
        self.value += amount

    def reset(self):
        self.value = 0

    def draw(self, surface):
        score_surface = self.font.render(f"Score: {self.value}", True, self.color)
        surface.blit(score_surface, self.pos)