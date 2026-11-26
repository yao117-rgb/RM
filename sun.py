import time
import random
class Sun:
 def __init__(self,value=25):
  self.x=random.randint(1.5)
  self.y=random.randint(1.5)
  self.value=value
  self.collect=False
  self.ALL_value=0
 def spawn(self,interval=5.0):
  self.interval=interval
  self.last_spawn_time=time.time()
  now=time.time()
  if time.time()-self.last_spawn_time>=self.interval:
   self.last_spawn_time=now
   return True
  return False
 def __collect(self):
  if not self.collect:
   self.collect=True
   self.ALL_value += self.value
   return self.ALL_value
 def __repr__(self):
  return f"self.ALL_value"
 



