from fastapi import FastAPI, WebSocket

from orchestrator.session import run_session

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    await run_session(ws)
