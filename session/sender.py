from fastapi import WebSocket
import asyncio

async def sender(ws: WebSocket, output_queue: asyncio.Queue):
    while True:
        token = await output_queue.get()
        await ws.send_text(token)
        output_queue.task_done()
