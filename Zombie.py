import time
import random
class Zombie:
 def __init__(self,Zombie_tpye,hp,col_y,speed,attack_CD,amount):
    self.tpye=Zombie_tpye
    self.hp=hp
    self.col_y=col_y
    self.speed=speed
    self.attack_CD=attack_CD
    self.amount=amount
    print("名字：",self.tpye)
    print("出现在：",self.col_y)
    print("速度:",self.speed)
    print("CD:",self.attack_CD)#变量名字为self.的后缀
    print("血量：",self.hp)

 def update(self,X):
    self.X=X
    self.ave=True
    self.col_y+=self.speed
    if self.col_y>=10:
      self.ave=False
    if not self.ave:
     self.ave=False

 def attack_CD(self):
    self.last_spawn_time=time.time()
    if time.time()-self.last_spawn_time>=self.attack_CD:
      now=time.time()
      self.ave= True
      amount = random.randint(1,10)#随即