# bullet 类
# time: 2026-12-16
# location: Wuhan Hell

import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """一个对飞船发射的子弹进行管理的类"""

    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.screen = screen

        # 在(0,0)处创建一个表示子弹的矩形, 再 设置一个正确的位置i
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width,
            ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # 存储用小数表示的子弹位置
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color 
        self.speed_factor =  ai_settings.bulletd_speed_factor 

        
