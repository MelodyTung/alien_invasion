# bullet 类
# time: 2026-12-16
# location: Wuhan Hell

import pygame
from pygame.sprite 

class Bullet(Sprite):
    """一个对飞船发射的子弹"""

    def __init__(self, ai_setting, screen, ship):
        """在飞船所处的位置创建一个子弹对象"""
        super().__init__()
        self.screen = screen

        # 在(0,0)处创建一个表示子弹的矩形, 再设置正确的位置
        