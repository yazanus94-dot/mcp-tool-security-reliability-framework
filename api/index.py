from mcpscanner.api.api import app

if not any(getattr(r, "path", None) == "/" for r in app.routes):
    @app.get("/", tags=["status"])
    async def root():
        return {
            "service": "mcp-tool-security-reliability-framework",
            "status": "ok",
            "docs": "/docs",
            "openapi": "/openapi.json",
        }
