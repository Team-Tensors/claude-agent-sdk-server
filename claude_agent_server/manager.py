import asyncio
import logging
from pathlib import Path
from typing import Dict, Optional, Set
from .models import Job, JobStatus, JobCost
from .config import config

logger = logging.getLogger("claude-agent-server")

class JobManager:
    def __init__(self):
        self.jobs: Dict[str, Job] = {}
        self.running_tasks: Set[asyncio.Task] = set()

    def create_job(self) -> Job:
        job = Job()
        self.jobs[job.id] = job
        return job

    def get_job(self, job_id: str) -> Optional[Job]:
        return self.jobs.get(job_id)

    async def run_agent(self, job: Job, prompt_path: str):
        # Lazy import SDK
        from claude_agent_sdk import (
            AssistantMessage,
            ClaudeAgentOptions,
            ResultMessage,
            SystemMessage,
            TextBlock,
            query,
        )

        job.status = JobStatus.RUNNING
        job.log("SYSTEM", f"Starting agent job with prompt: {prompt_path}")

        try:
            raw_prompt = Path(prompt_path).read_text()
            
            # Create artifact directories
            for subdir in ["screenshots", "workflow-docs"]:
                (config.cwd / "artifacts" / subdir).mkdir(parents=True, exist_ok=True)

            agent_prompt = (
                "Execute the workflow defined in the execution prompt below end-to-end. "
                "Follow every stage in order, call the required Playwright MCP tools to "
                "drive the WSO2 Integrator UI in code-server, capture every mandatory "
                "screenshot (exactly 7), and write the final workflow document to artifacts/workflow-docs/. "
                "Do NOT ask for confirmation.\n\n---\n\n" + raw_prompt
            )

            async for message in query(
                prompt=agent_prompt,
                options=ClaudeAgentOptions(
                    model=config.model,
                    cwd=str(config.cwd),
                    allowed_tools=[
                        "Bash", "Read", "Write", "Edit",
                        "mcp__playwright__browser_navigate",
                        "mcp__playwright__browser_navigate_back",
                        "mcp__playwright__browser_click",
                        "mcp__playwright__browser_type",
                        "mcp__playwright__browser_fill_form",
                        "mcp__playwright__browser_take_screenshot",
                        "mcp__playwright__browser_run_code",
                        "mcp__playwright__browser_snapshot",
                        "mcp__playwright__browser_evaluate",
                        "mcp__playwright__browser_wait_for",
                        "mcp__playwright__browser_select_option",
                        "mcp__playwright__browser_press_key",
                        "mcp__playwright__browser_hover",
                        "mcp__playwright__browser_drag",
                        "mcp__playwright__browser_tabs",
                        "mcp__playwright__browser_close",
                        "mcp__playwright__browser_resize",
                        "mcp__playwright__browser_handle_dialog",
                        "mcp__playwright__browser_file_upload",
                        "mcp__playwright__browser_install",
                        "mcp__playwright__browser_console_messages",
                        "mcp__playwright__browser_network_requests",
                    ],
                    mcp_servers={
                        "playwright": {
                            "command": "npx",
                            "args": [
                                "@playwright/mcp@latest",
                                "--headless",
                                "--viewport-size=1720,968",
                                f"--output-dir={config.cwd}/artifacts/screenshots",
                                "--output-mode", "stdout",
                            ],
                        }
                    },
                    permission_mode="acceptEdits",
                    max_buffer_size=config.max_buffer_size,
                ),
            ):
                if isinstance(message, SystemMessage):
                    job.log("SYSTEM", f"subtype={getattr(message, 'subtype', 'unknown')}")

                elif isinstance(message, AssistantMessage):
                    for block in message.content:
                        if isinstance(block, TextBlock):
                            job.log("CLAUDE", block.text)
                        elif hasattr(block, "name"):
                            # Truncate tool input for logs
                            tool_input = str(getattr(block, "input", ""))
                            truncated = tool_input[:200] + "..." if len(tool_input) > 200 else tool_input
                            job.log("TOOL", f"{block.name} → {truncated}")

                elif isinstance(message, ResultMessage):
                    job.log("RESULT", str(message.result))
                    usage = getattr(message, "usage", None)
                    if usage:
                        job.cost = JobCost(
                            totalCostUsd=getattr(message, "total_cost_usd", None),
                            inputTokens=getattr(usage, "input_tokens", 0),
                            outputTokens=getattr(usage, "output_tokens", 0),
                            cacheReadTokens=getattr(usage, "cache_read_input_tokens", 0),
                            cacheWriteTokens=getattr(usage, "cache_creation_input_tokens", 0),
                            numTurns=getattr(message, "num_turns", 0)
                        )

            job.status = JobStatus.DONE
            job.log("SYSTEM", "Job completed successfully.")

        except Exception as exc:
            job.status = JobStatus.ERROR
            job.log("ERROR", str(exc))
            logger.exception(f"Error in job {job.id}")

manager = JobManager()
