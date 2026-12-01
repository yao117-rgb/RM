import plant
import zhidan
import time
class Peashooter:
    def __init__(self, x, y):
        # 展示
        Pea = plant.Plant("Peashooter", 14, 100, 120, 300, x, y)
        self.name = Pea.Name
        self.time = Pea.time       # 攻击冷却CD
        self.hp = Pea.hp
        self.x = Pea.Git_x
        self.y = Pea.Git_y
        self.last_shoot_time = time.time() # 记录上次射击时间

    def shoot(self):
        # 检查是否冷却完毕 (假设CD时间是秒)
        now = time.time()
        if now - self.last_shoot_time >= 2: # 为了方便测试，这里假设冷却固定为2秒
            self.last_shoot_time = now
            # 生成一颗子弹：起点是植物位置，伤害50，速度0.5
            new_bullet = zhidan.NormalBullet(self.x, self.y, damage=50, speed=0.5)
            print("🌱 豌豆射手发射了一颗子弹！")
            return new_bullet
        return None