class gjfsw:

    def __init__(self,speed,Zombie_damage):
        self.speed=speed
        self.damage=Zombie_damage
        print("伤害：",self.damage)
        print("射速:",self.speed)
    def update(self,plant_hp):
        self.hp=plant_hp#植物血量
        self.ave=True
        if abs(self.plant_col-self.Zombie_col)==1:
            self.plant_hp-=self.damage
        if self.plant_hp==0:
            self.ave=False
        return
