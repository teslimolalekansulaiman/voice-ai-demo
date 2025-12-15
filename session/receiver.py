from fastapi import WebSocket, WebSocketDisconnect
import asyncio

async def receiver(ws: WebSocket, input_queue: asyncio.Queue):
    try:
        while True:
            msg = await ws.receive_text()
            await input_queue.put(msg)
    except WebSocketDisconnect:
        pass
