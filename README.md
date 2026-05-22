# Claude Agent SDK HTTP Server

A REST API wrapper for the Claude Agent SDK, designed to run workflows and stream logs.

## Features
- **REST API**: POST jobs and poll status/logs.
- **MCP Integration**: Pre-configured with Playwright MCP for browser automation.
- **Cross-Platform**: Works on macOS, Windows, and Linux.
- **Configurable**: Easily configure via CLI or environment variables.
- **OpenAPI Support**: Includes `openapi.yaml` for easy integration with WSO2 and other tools.


## Installation

### 1. Using pip (Recommended for all platforms)
```bash
# Clone the repository
git clone https://github.com/yourusername/claude-agent-sdk-server.git
cd claude-agent-sdk-server

# Install the package
pip install .
```

### 2. Using Docker (Windows/Linux/macOS)
```bash
docker build -t claude-agent-server .
# macOS/Linux:
docker run -p 8765:8765 -e ANTHROPIC_API_KEY=your_key claude-agent-server
# Windows (PowerShell):
docker run -p 8765:8765 -e ANTHROPIC_API_KEY="your_key" claude-agent-server
```


### 3. Using Homebrew (macOS/Linux)
```bash
brew install yourusername/tap/claude-agent-server
```

## Usage

Start the server:
```bash
claude-agent-server --port 8765 --host 127.0.0.1
```

### API Endpoints

- `POST /run`: Submit a job.
  ```json
  { "prompt_path": "path/to/prompt.txt" }
  ```
- `GET /jobs/{job_id}`: Get job status and logs.
- `GET /health`: Health check.
- `POST /shutdown`: Graceful shutdown.

## Configuration

| CLI Argument | Env Var | Default |
|--------------|---------|---------|
| `--port` | `AGENT_SERVER_PORT` | `8765` |
| `--host` | `AGENT_SERVER_HOST` | `127.0.0.1` |
| `--model` | `AGENT_SERVER_MODEL` | `claude-3-7-sonnet-20250219` |
| `--cwd` | `AGENT_SERVER_CWD` | Current Dir |

## Environment Variables
Create a `.env` file in your working directory, or set them directly:

### macOS/Linux
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

### Windows (Command Prompt)
```cmd
set ANTHROPIC_API_KEY=your_api_key_here
```

### Windows (PowerShell)
```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

