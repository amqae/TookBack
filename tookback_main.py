import pygame
import sys
import constant as st
from event_listener import Event
from draw import Draw
from element import Element


class Game:
    """游戏主类"""
    def __init__(self):
        self.screen = pygame.display.set_mode(
            (st.SCREEN_WIDTH, st.SCREEN_HEIGHT)
        )  # 创建窗口
        pygame.display.set_caption(st.GAME_TITLE)  # 设置窗口标题

    def loop(self):
        """主循环"""
        event = Event()  # 事件监听实例
        draw = Draw()  # 画面更新类
        element = Element()  # 元素仓库类
        while True:
            event.listen(element)  # 事件监听
            draw.show(element, self.screen)  # 画面更新
            element.run()  # 逻辑更新


if __name__ == "__main__":
    game = Game()
    game.loop()