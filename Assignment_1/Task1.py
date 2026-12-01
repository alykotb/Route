"""
=============================================================================
Assignment: Python Concurrency & Async Execution
Instructions: Review the task requirements and objectives listed below.
=============================================================================
"""

# =============================================================================
# Task 1: Pure Synchronous Execution
# =============================================================================
"""
Objective: Understand execution blocking in synchronous programs.

Requirements:
- Create a function called: run_sync_tasks()
- Execute 8 tasks using: time.sleep()
- Each task must print: Start -> delay -> Finish
- Calculate the total execution time
- Each task starts only after the previous one finishes
- Execution is fully sequential
"""

import asyncio
import time
import threading

start = time.time()

def task(task, waiting_time):
    print(task + " :")
    print('Start')
    time.sleep(waiting_time)
    print('delay') # printing "delay" in the middle of the waiting time
    time.sleep(waiting_time)
    print('Finish')

def run_sync_tasks():
     tasks = []

      # creating a list of 8 threads
     for i in range(0,8):
      tasks.append(threading.Thread(target=task("Task "+str(i+1), 3))) 
     
     tasks[0].start()
     tasks[1].start()
     tasks[2].start()
     tasks[3].start()
     tasks[4].start()
     tasks[5].start()
     tasks[6].start()
     tasks[7].start()


run_sync_tasks()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")