import argparse
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("claude-agent-server")

class ServerConfig:
    def __init__(self):
        parser = argparse.ArgumentParser(description="Claude Agent SDK HTTP server")
        parser.add_argument("--port", type=int, default=int(os.environ.get("AGENT_SERVER_PORT", 8765)))
        parser.add_argument("--host", type=str, default=os.environ.get("AGENT_SERVER_HOST", "127.0.0.1"))
        parser.add_argument("--model", type=str, default=os.environ.get("AGENT_SERVER_MODEL", "claude-sonnet4-6"))
        parser.add_argument("--cwd", type=str, default=os.environ.get("AGENT_SERVER_CWD", str(Path.cwd())))
        parser.add_argument("--max-buffer-size", type=int, default=32 * 1024 * 1024)
        
        args = parser.parse_args()
        self.port = args.port
        self.host = args.host
        self.model = args.model
        self.cwd = Path(args.cwd).resolve()
        self.max_buffer_size = args.max_buffer_size

        # Load environment variables
        load_dotenv(self.cwd / ".env")
        os.environ.pop("CLAUDECODE", None)

config = ServerConfig()
