import asyncio
from typing import Callable, Any

class TaskScheduler:
    def __init__(self, max_concurrent_tasks: int = 5):
        self.max_concurrent_tasks = max_concurrent_tasks
        self.tasks = []
        self.semaphore = asyncio.Semaphore(max_concurrent_tasks)

    def add_task(self, func: Callable, *args: Any, **kwargs: Any):
        self.tasks.append((func, args, kwargs))

    async def _run_task(self, func: Callable, *args: Any, **kwargs: Any):
        async with self.semaphore:
            await func(*args, **kwargs)

    async def run(self):
        await asyncio.gather(*(self._run_task(func, *args, **kwargs) for func, args, kwargs in self.tasks))
