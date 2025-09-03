import asyncio
from typing import Dict

# B1: no idempotency key; duplicate work possible
_processed: Dict[str, int] = {}

async def process_event(event_id: str):
    await asyncio.sleep(0.05)
    _processed[event_id] = _processed.get(event_id, 0) + 1
    return _processed[event_id]

async def rotate_keys_background():
    # A3: no cancellation handling/visibility
    await asyncio.sleep(0.2)
    return True
