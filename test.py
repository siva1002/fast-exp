import asyncio
async def async_task_1():
   await asyncio.sleep(3)
async def async_task_2():
    print("Task2 print")
#    await asyncio.sleep(1)
    
async def my_sequential_coroutine():
    print("Start of coroutine")
    
    # 1st await
    result1 = await async_task_1() 
    print(f"Task 1 completed with result: {result1}")
    
    # 2nd await
    result2 = await async_task_2()
    print(f"Task 2 completed with result: {result2}")
    
    print("End of coroutine")
    return result1, result2

asyncio.run(my_sequential_coroutine())