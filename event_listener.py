import pygame
import sys
from element import Element
# from tookback_main import Game


class Event:
    """事件监听"""
    def __init__(self):
        pass

    def listen(self, element: Element):
        flag = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # 窗口关闭事件
                flag = True
            elif event.type == pygame.KEYDOWN:  # 键盘按下事件
                if event.key == pygame.K_ESCAPE:  # ESC键退出
                    flag = True
        if flag:
            pygame.quit()
            sys.exit()