# =============================================================================
# Task 5: Yielding Inside Single Thread
# =============================================================================
"""
Objective: Understand cooperative multitasking.

Requirements:
- Inside a loop use: await asyncio.sleep(0)
- Event loop can switch between tasks
- Improved responsiveness
"""

import asyncio
import time
import threading

start = time.time()

shared_counter = 0
lock = asyncio.Lock()

async def taskA():
     print("Step A0 ")
     await asyncio.sleep(0)
     print("Step A1 ")
     await asyncio.sleep(0)
     print("Step A2 ")
     await asyncio.sleep(0)
     print("Step A3 ")
     await asyncio.sleep(0)
     print("Step A4 ")
     await asyncio.sleep(0)
     print("Step A5 ")
     await asyncio.sleep(0)

async def taskB():
     print("Step B0 ")
     await asyncio.sleep(0)
     print("Step B1 ")
     await asyncio.sleep(0)
     print("Step B2 ")
     await asyncio.sleep(0)
     print("Step B3 ")
     await asyncio.sleep(0)
     print("Step B4 ")
     await asyncio.sleep(0)
     print("Step B5 ")
     await asyncio.sleep(0)


async def main():
     
     t1 = asyncio.create_task(taskA())
     t2 = asyncio.create_task(taskB())

     await t1
     await t2



asyncio.run(main())

main()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")