from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import logging
import time

from app.routers import purchase_orders, vendors, goods_receipts, gl

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Mock IFS ERP API",
    description="""
    Mock implementation of IFS Cloud REST API for AP automation development.

    Mirrors real IFS Cloud REST API contracts so agents built against this mock
    work with live IFS with a one-line endpoint swap.

    ## Endpoints
    - **Purchase Orders** — fetch POs by number, list by supplier/status
    - **Vendors** — fetch vendor master records, check approval status
    - **Goods Receipts** — verify goods were received before payment
    - **General Ledger** — list GL accounts, post approved invoices

    ## Auth note
    In production IFS, all endpoints require OAuth2 Bearer token.
    This mock uses a simple API key header (X-IFS-API-Key) for local dev.
    """,
    version="1.0.0",
)


# ─── Middleware: request logging ─────────────────────────────
# Every request gets logged with timing — this is observability at the API level

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = round((time.time() - start) * 1000, 2)
    logger.info(
        f"{request.method} {request.url.path} "
        f"→ {response.status_code} ({duration}ms)"
    )
    return response


# ─── Routers ─────────────────────────────────────────────────

app.include_router(purchase_orders.router)
app.include_router(vendors.router)
app.include_router(goods_receipts.router)
app.include_router(gl.router)


# ─── Health check ────────────────────────────────────────────

@app.get("/health", tags=["System"])
def health_check():
    """
    Health check endpoint.
    Azure Container Apps and GitHub Actions CI use this to verify the service is up.
    """
    return {
        "status": "healthy",
        "service": "mock-ifs-api",
        "version": "1.0.0"
    }


@app.get("/", tags=["System"])
def root():
    return {
        "message": "Mock IFS ERP API is running",
        "docs": "/docs",
        "health": "/health"
    }
