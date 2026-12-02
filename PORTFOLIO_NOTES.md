# MCP Tool-Calling Security & Reliability Testing Framework

Base implementation adapted from `cisco-ai-defense/mcp-scanner` for auditing Model Context Protocol (MCP) servers, tool definitions, prompts, and resources.

## Key Engineering Highlights
- **Security & Tool Inspection:** Supports scanning MCP servers and tool metadata for prompt injection, tool poisoning, and unsafe behavior.
- **Transport Coverage:** Works across standard MCP transports (`stdio`, SSE, and streamable HTTP) via CLI and SDK workflows.
- **Sanitized Repository:** Stripped of local environment files, credentials, and personal metadata.
