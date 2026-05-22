import asyncio
from pathlib import Path
from aiohttp import web
from ..models import RunRequest
from ..manager import manager
from ..config import config

async def post_run(request: web.Request) -> web.Response:
    try:
        data = await request.json()
        req = RunRequest(**data)
    except Exception as e:
        return web.json_response({"error": f"Invalid request body: {str(e)}"}, status=400)

    resolved_path = Path(req.prompt_path)
    if not resolved_path.is_absolute():
        resolved_path = config.cwd / req.prompt_path

    if not resolved_path.exists():
        return web.json_response({"error": f"Prompt file not found: {resolved_path}"}, status=404)

    job = manager.create_job()
    task = asyncio.create_task(manager.run_agent(job, str(resolved_path)))
    manager.running_tasks.add(task)
    task.add_done_callback(manager.running_tasks.discard)

    return web.json_response({"job_id": job.id})

async def get_job(request: web.Request) -> web.Response:
    job_id = request.match_info.get("job_id")
    job = manager.get_job(job_id)
    if not job:
        return web.json_response({"error": "Job not found"}, status=404)
    return web.json_response(job.model_dump())
