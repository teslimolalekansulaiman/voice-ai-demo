import asyncio
from llm.stream import fake_llm_stream

async def llm_worker(input_queue: asyncio.Queue, output_queue: asyncio.Queue):
    while True:
        text = await input_queue.get()

        async for token in fake_llm_stream(text):
            await output_queue.put(token)

        input_queue.task_done()
