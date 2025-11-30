import pygame
from element import Element
import constant as st


class Draw:
    """画面更新类"""
    def __init__(self):
        pass

    def show(self, element: Element, screen: pygame.Surface):
        # 填充背景
        screen.fill(st.BLACK)
        # 绘制FPS参数
        text_surface = st.fps_font.render(
            f"{element.fps: 0.3f}",  # 第1个参数：文本内容
            True,  # 第2个参数：是否抗锯齿
            st.WHITE  # 第3个参数：文字颜色（RGB元组）
        )
        # 将文字Surface绘制到屏幕指定位置
        screen.blit(text_surface, (0, 0))
        # 更新显示（双缓冲机制）
        pygame.display.flip()