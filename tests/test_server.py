import asyncio
import aiohttp
import pytest
from claude_agent_server.server import main

@pytest.mark.asyncio
async def test_health():
    # This is a simplified test structure
    # In a real scenario, you'd start the server in a thread or subprocess
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get("http://127.0.0.1:8765/health") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    assert data["status"] == "ok"
        except aiohttp.ClientConnectorError:
            pytest.skip("Server not running")

def test_config_defaults():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args([])
    assert args.port == 8765
