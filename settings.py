class Settings:
    """存储<外星人入侵>的所有设置的类"""

    def __init__(self):
        """初始化游戏的设置"""
        # 屏幕设置
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        # self.bg_color = (0, 0, 255)
        self.ship_speed_factor = 1.5
        self.ship_limit = 3
        # add shooting features

        self.bullet_speed_factor = 3
        self.bullet_width = 3
        # self.bullet_width = 300
        self.bullet_height = 15
        self.bullet_color = 60, 60, 60
        self.bullets_allowed = 3

        # alien
        self.alien_speed_factor = 1
        self.fleet_drop_speed =5 
        # fleet_direction为1表示向->移动, -1 表示向<-移动
        self.fleet_direction = 1



