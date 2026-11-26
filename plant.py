class Plant:

   def __init__(self,Name,CD_time,Sun_amount,ALL_amount,hp,Git_x,Git_y):
        self.Name=Name
        self.time=CD_time
        self.amount=Sun_amount
        self.ALL_amount=ALL_amount
        self.Git_x=Git_x
        self.Git_y=Git_y
        self.hp=hp
        #__init__不能写return

   def Sun(self):  
        if self.amount>=self.ALL_amount:
         return f"{self.amount}"
        else :
         return f"数量不足，无法放置"     

   def PlantGit(self):  
      sit=True
      if sit==False:
         return f"不可放置"
      else :
         sit=True
         return f"放置:({self.Git_x},{self.Git_y})"
