import asyncio
from typing import AsyncGenerator

async def fake_llm_stream(prompt: str) -> AsyncGenerator[str, None]:
    """
    Simulates an LLM streaming tokens one by one.
    This mimics OpenAI / Claude streaming behavior.
    """
    words = prompt.split()

    for word in words:
        await asyncio.sleep(1)  # simulate model latency
        yield word
