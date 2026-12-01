
# =============================================================================
# Task 4: Blocking CPU Inside Event Loop
# =============================================================================
"""
Objective: Understand why CPU-bound operations break async workflows.

Requirements:
- Create a function called: heavy_cpu_function() that contains a large loop or heavy computation
- Run it directly inside an async main function
- Other async tasks stop running
- Event loop becomes blocked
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

    # await heavy_cpu_function()
    await asyncio.gather(
      task("Task 1", 3),
      task("Task 2", 3),
      task("Task 3", 3),
      heavy_cpu_function()
    )



asyncio.run(main())

main()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")
