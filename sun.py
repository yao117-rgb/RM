import time#调用
import random
class Sun:
 def __init__(self,value=25):
  self.x=random.randint(1,5)#随机掉落
  self.y=random.randint(1,5)
  self.value=value
  self.collect=False
  self.ALL_value=0#初始值


 def spawn(self,interval=5.0):
  self.interval=interval
  self.last_spawn_time=time.time()#上一次循环的时间
  now=time.time()#现在的时间
  if time.time()-self.last_spawn_time>=self.interval:
   self.last_spawn_time=now
   return True
  return False#不执行

 
 def __collect(self):
  if not self.collect:#现在建起来，如果没建的话
   self.collect=True
   self.ALL_value += self.value
   return self.ALL_value


  
 def __repr__(self):
  return f"self.ALL_value"
 



