import asyncio
from fastapi import WebSocket

from llm.stream import fake_llm_stream
from session.receiver import receiver
from session.sender import sender
from session.llm_worker import llm_worker


async def run_session(ws: WebSocket):
    input_queue = asyncio.Queue(maxsize=2)
    output_queue = asyncio.Queue(maxsize=2)

    llm_task = None  # 👈 track current LLM stream

    async def llm_runner(text: str):
        try:
            async for token in fake_llm_stream(text):
                await output_queue.put(token)
        except asyncio.CancelledError:
            print("LLM cancelled")
            raise

    async def controller():
        nonlocal llm_task

        while True:
            text = await input_queue.get()

            # 🔥 cancel old LLM if running
            if llm_task and not llm_task.done():
                llm_task.cancel()
                try:
                    await llm_task
                except asyncio.CancelledError:
                    pass

            # 🚀 start new LLM stream
            llm_task = asyncio.create_task(llm_runner(text))

            input_queue.task_done()

    tasks = [
        asyncio.create_task(receiver(ws, input_queue)),
        asyncio.create_task(controller()),
        asyncio.create_task(sender(ws, output_queue)),
    ]

    try:
        await asyncio.gather(*tasks)
    finally:
        for task in tasks:
            task.cancel()

