from fastapi import Request
from mcpscanner.api.api import app

@app.middleware("http")
async def normalize_vercel_path(request: Request, call_next):
    path = request.scope.get("path", "")
    for prefix in ("/api/index", "/app"):
        if path == prefix:
            request.scope["path"] = "/"
            break
        if path.startswith(prefix + "/"):
            request.scope["path"] = path[len(prefix):]
            break
    return await call_next(request)

if not any(getattr(r, "path", None) == "/" for r in app.routes):
    @app.get("/", tags=["status"])
    async def root():
        return {
            "service": "mcp-tool-security-reliability-framework",
            "status": "ok",
            "docs": "/docs",
            "openapi": "/openapi.json",
        }
