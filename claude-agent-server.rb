class ClaudeAgentServer < Formula
  desc "Claude Agent SDK HTTP Server"
  homepage "https://github.com/yourusername/claude-agent-sdk-server"
  url "https://github.com/yourusername/claude-agent-sdk-server/archive/refs/tags/v0.1.0.tar.gz"
  sha256 "REPLACE_WITH_ACTUAL_SHA256"
  license "Apache-2.0"

  depends_on "python@3.11"
  depends_on "node" # for npx playwright/mcp

  def install
    virtualenv_install_with_resources
  end

  test do
    system "#{bin}/claude-agent-server", "--help"
  end
end
