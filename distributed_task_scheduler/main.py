import asyncio
from scheduler import TaskScheduler

async def sample_task(name, delay):
    await asyncio.sleep(delay)
    print(f"Task {name} completed after {delay} seconds")

async def main():
    scheduler = TaskScheduler(max_concurrent_tasks=3)

    # Add tasks dynamically
    for i in range(10):
        scheduler.add_task(sample_task, f"T{i}", i % 4)

    await scheduler.run()

if __name__ == "__main__":
    asyncio.run(main())
