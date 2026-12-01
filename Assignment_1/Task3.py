# =============================================================================
# Task 3: Async Concurrent Using gather()
# =============================================================================
"""
Objective: Understand real concurrency using asyncio.

Requirements:
- Create a list of tasks
- Use: await asyncio.gather(...) to execute them
- All tasks start almost at the same time
- Execution time becomes significantly shorter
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

    await asyncio.gather(
      task("Task 1", 3),
      task("Task 2", 3),
      task("Task 3", 3)
    )



asyncio.run(main())

main()

end = time.time()

exec_time = end-start

print("Execution time is " + str(exec_time) +"seconds.")