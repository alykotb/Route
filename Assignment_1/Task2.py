# =============================================================================
# Task 2: Async Sequential (Without gather)
# =============================================================================
"""
Objective: Understand that async does NOT automatically mean parallel.

Requirements:
- Use async functions
- Create an async task function
- Call tasks like this: await task() inside a loop
- Execution remains sequential
- Total execution time is similar to synchronous execution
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

async def main():

    await task("Task 1", 3)
    await task("Task 2", 3)
    await task("Task 3", 3)



asyncio.run(main())

main()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")