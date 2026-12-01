# =============================================================================
# Task 8: Async + Thread Synchronization Hybrid
# =============================================================================
"""
Objective: Combine async workflows with threads and synchronization.

Requirements:
- Async tasks should request CPU work
- CPU work must run inside a thread
- Thread modifies a shared variable protected by Lock
- Async orchestration with thread safety
- Parallel execution without data corruption
"""
import asyncio
import time
import threading

start = time.time()
shared_counter = 0
lock = asyncio.Lock()

async def task():

      global lock
      global shared_counter
      i = 0
      while(i<1000):   
            await lock.acquire()
            i+=1
            shared_counter +=1
            lock.release()
            await asyncio.sleep(0)


async def main():

     t1 = asyncio.create_task(task())
     t2 = asyncio.create_task(task())
     t3 = asyncio.create_task(task())
     t4 = asyncio.create_task(task())
     t5 = asyncio.create_task(task())
     t6 = asyncio.create_task(task())
     t7 = asyncio.create_task(task())
     t8 = asyncio.create_task(task())
     t9 = asyncio.create_task(task())
     t10 = asyncio.create_task(task())

     await t1
     await t2
     await t3
     await t4
     await t5
     await t6
     await t7
     await t7
     await t9
     await t10

asyncio.run(main())

main()

end = time.time()

print(shared_counter)

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")
