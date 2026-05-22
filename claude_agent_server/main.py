import logging
from aiohttp import web
from .config import config
from .routes.jobs import post_run, get_job
from .routes.system import get_health, post_shutdown

logger = logging.getLogger("claude-agent-server")

def create_app():
    app = web.Application()
    app.router.add_post("/run", post_run)
    app.router.add_get("/jobs/{job_id}", get_job)
    app.router.add_get("/health", get_health)
    app.router.add_post("/shutdown", post_shutdown)
    return app

def main():
    app = create_app()
    
    logger.info(f"Starting Claude Agent Server on {config.host}:{config.port}")
    logger.info(f"Model: {config.model} | CWD: {config.cwd}")

    web.run_app(app, host=config.host, port=config.port)

if __name__ == "__main__":
    main()
