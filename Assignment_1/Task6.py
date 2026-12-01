# =============================================================================
# Task 6: Using asyncio.to_thread()
# =============================================================================
"""
Objective: Solve blocking issues using threads.

Requirements:
- Run the heavy CPU function using: await asyncio.to_thread(...)
- Light async tasks continue running smoothly
- Event loop remains responsive
"""
import asyncio
import time

start = time.time()

async def task(task, waiting_time):
    print(task + " :")
    print('Start')
    await asyncio.sleep(waiting_time)
    print('delay')
    await asyncio.sleep(waiting_time)
    print('Finish')

async def heavy_cpu_function():
    print("Blocking function")
    while 1:
        pass

async def main():

    # await asyncio.to_thread(heavy_cpu_function)
    await asyncio.gather(
      asyncio.to_thread(heavy_cpu_function),
      task("Task 1", 3),
      task("Task 2", 3),
      task("Task 3", 3)
    )


asyncio.run(main())

main()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")