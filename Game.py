import time
import Zombie
import Peashooter
from zhidan import NormalBullet

def startgame():
    print("*****************************")
    print("点击任意开始游戏（输入回车）")
    print("*****************************")
    #input() # 暂停等待
    
    # 1. 初始化植物和僵尸
    # 假设植物在 X=1 的位置，僵尸在 X=10 的位置
    p1 = Peashooter.Peashooter(x=1, y=2)
    
    #  Zombie __init__ 参数是 (Zombie_tye, hp, col_y, speed, attack_CD, amount)
    z1 = Zombie.Zombie("普通僵尸", 700, col_y=10, speed=0.05, attack_CD=2, amount=1)
    
    bullets = [] # 用来存放场上所有飞行中的子弹
    
    print("\n=== 游戏开始 ===")
    
    # 2. 游戏主循环
    while True:
        # 这里控制一下循环速度，防止电脑风扇狂转 (相当于游戏帧率)
        time.sleep(0.1) 
        
        # --- 植物行为 ---
        if p1.hp > 0:
            new_b = p1.shoot()
            if new_b:
                bullets.append(new_b)
        
        # --- 僵尸行为 ---
        if z1.hp > 0:
            # 假设僵尸向左移动，调用你代码里的 update (需要修改你 Zombie 里的坐标逻辑)
            z1.col_y -= z1.speed 
            # print(f"僵尸位置: {z1.col_y:.2f}") # 取消注释可以看到僵尸移动
        
        # --- 子弹行为与碰撞检测 ---
        for b in bullets[:]: # 遍历子弹列表的副本
            b.update() # 子弹向前飞
            
            # 检查是否击中僵尸
            if z1.hp > 0 and b.hit(z1):
                bullets.remove(b) # 击中后把子弹从列表中移除
                
            # 如果子弹飞出了屏幕，也移除
            if b.x > 15:
                bullets.remove(b)

        # --- 游戏结束判定 ---
        if z1.hp <= 0:
            print("🎉 胜利！僵尸被消灭了！")
            break
            
        if z1.col_y <= p1.x:
            print("💀 失败！僵尸吃掉了你的脑子！")
            break

if __name__ == "__main__":
    startgame()