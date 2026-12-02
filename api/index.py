from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from mcpscanner.api.app import app as _existing_app
    app = _existing_app
except ImportError:
    from mcpscanner.api.router import router

    app = FastAPI(
        title="MCP Tool Security & Reliability Framework",
        description="Static, YARA, Behavioral, and LLM security scanner for MCP servers and tool definitions.",
        version="1.0.0",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(router)

if not any(getattr(r, "path", None) == "/" for r in app.routes):
    @app.get("/", tags=["status"])
    async def root():
        return {
            "service": "mcp-tool-security-reliability-framework",
            "status": "ok",
            "docs": "/docs",
            "openapi": "/openapi.json",
        }
