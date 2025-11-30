import pygame
import constant as st


class Element:
    """元素仓库与逻辑"""
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.fps = st.FPS;

    def run(self):
        """逻辑运行"""
        time = self.clock.tick(st.FPS)
        self.fps = 1 / time * 1000

