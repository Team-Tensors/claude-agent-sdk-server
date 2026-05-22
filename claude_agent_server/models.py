import uuid
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
import logging

logger = logging.getLogger("claude-agent-server")

class JobStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    ERROR = "error"

class JobCost(BaseModel):
    totalCostUsd: Optional[float] = None
    inputTokens: int = 0
    outputTokens: int = 0
    cacheReadTokens: int = 0
    cacheWriteTokens: int = 0
    numTurns: int = 0

class Job(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    status: JobStatus = JobStatus.QUEUED
    logs: List[str] = Field(default_factory=list)
    cost: Optional[JobCost] = None

    def log(self, label: str, text: str):
        self.logs.append(f"[{label}] {text}")
        logger.info(f"Job {self.id} | [{label}] {text[:100]}...")

class RunRequest(BaseModel):
    prompt_path: str
