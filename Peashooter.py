import plant
import zhidan
import time
Pea=plant.Plant("Peashooter",14,100,120,300,2,3)
sun=Pea.Sun()
git=Pea.PlantGit()
print("阳光需：",sun)
print(git)
print("名字:",Pea.Name)
print("CD:",Pea.time)#变量名字为self.的后缀
print("血量：",Pea.hp)
Shoot=zhidan.DamageTest(1)
bullet=Shoot.func_a("Wu",2,1,50)
#省略子弹循环
