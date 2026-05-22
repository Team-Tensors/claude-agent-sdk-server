import asyncio
import logging
from aiohttp import web

logger = logging.getLogger("claude-agent-server")

async def get_health(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

async def post_shutdown(request: web.Request) -> web.Response:
    logger.info("Shutdown requested.")
    asyncio.get_event_loop().call_soon(asyncio.get_event_loop().stop)
    return web.json_response({"status": "shutting down"})
