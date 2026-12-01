# =============================================================================
# Task 7: Race Condition Simulation
# =============================================================================
"""
Objective: Understand thread synchronization and race conditions.

Requirements:
- Create a shared variable: shared counter = 0
- Run multiple threads modifying it
- Execute twice:
  * Without Lock
  * Using: threading.Lock()
- Different results between both cases
- Race condition problems without synchronization
"""

import asyncio
import time
import threading

start = time.time()

shared_counter = 0
lock = threading.Lock()

def task1():

      result = 0
      global lock
      global shared_counter

      #comment-out the next three lines to see the result without locking
      locked = lock.acquire()
      if locked:
           print("lock has been acquired successfully")
      while(shared_counter<10): 
            # print("looping")   
            result+=1
            shared_counter +=1
            time.sleep(1)
      #comment-out the next three lines to see the result without locking
      if locked:
         lock.release()
         print("lock has been released successfully")

      shared_counter = 0
      print("Task")
      print(result) # expected result is 10 for each thread, 
                    # if lock is removed it will be 5 for first thread 
                    # then 15 for the second


t1 = threading.Thread(target=task1)

t2 = threading.Thread(target=task1)

t1.start()
t2.start()