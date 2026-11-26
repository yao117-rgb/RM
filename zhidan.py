class DamageTest:
 def __init__(self, select_num):
        self.num = select_num
        # 数字 -> 对应函数，写在这里
        self.func_map = {
            1: self.func_a,
            2: self.func_b,
            3: self.func_c
        }#在外面加上while就可以循环，只要True就一直循环,在循环的时候INIT只会执行一次
 class func_a:
    
    def __init__(self,bullet_element,speed,amount,hp):
        self.element=bullet_element
        self.speed=speed
        self.amount=amount
        self.hp=hp
        
        print("子弹元素为：",self.element,"子弹速度为：",self.speed,"一次发射的子弹数量为：",self.amount,"单伤：",self.hp)
    def update(self,col_x):
        self.col=col_x
        self.alive=True
        self.exploded=False           
        if not self.alive:
         return
        self.col+=self.speed
        if self.col>=10:
            self.alive=False
            return
        self.update()
 class func_b:
    def __init__(self,centre_x,boom_scale,hp,zombie_x_list):
        self.boom_scale=boom_scale
        self.centre=centre_x
        self.hp=hp
        print("爆炸","范围：",self.boom_scale,"伤害：",self.hp)
    def esploded(self):  
        self.alive=True
        self.exploded=False
        zombie_x_list=[]
        for z_x in zombie_x_list:
            if self.centre_x==z_x:
                self.exploded=True
        if not self.alive:
            self.esploded(zombie_x_list)
        
 class func_c:
    def __init__(self,centre_x,hp,zombie_x_list):
        self.centre=centre_x
        self.hp=hp
        print("下砸","伤害：",{self.hp})
    def drop(self):
        self.alive=True
        self.drop=False
        zombie_x_list=[]
        for z_x in zombie_x_list:
            if abs(self.centre_x-z_x)<=1:
                self.exploded=True
            if not self.alive:
                self.drop(zombie_x_list)
        
  

    def run(self):
        # 判断数字是否存在，存在就调用对应函数
        if self.num in self.func_map:
            self.func_map[self.num]()
        else:
            print("没有这个选项！")
 