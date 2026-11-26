import plant
import sun
Pea=plant.Plant("SunPlant",14,25,120,300,2,1)
sun=Pea.Sun()
git=Pea.PlantGit()
print("阳光需：",sun)
print(git)
print("名字:",Pea.Name)
print("CD:",Pea.time)#变量名字为self.的后缀
print("血量：",Pea.hp)
print("技能:5秒落一个阳光")
""""
循环
while True:
Sun=sun.Sun(value=25)
"""
