import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.bot.telegram_bot import bot_manager
from app.config import BASE_DIR, get_settings
from app.database import init_db
from app.routers import auth, categories, dashboard, settings as settings_router, snacks, support, transactions
from app.services.scheduler import scheduler, start_scheduler, stop_scheduler

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    await bot_manager.start()
    start_scheduler()
    logger.info("Personal Finance Tracker siap digunakan.")
    try:
        yield
    finally:
        stop_scheduler()
        await bot_manager.stop()


app_settings = get_settings()
app = FastAPI(
    title=app_settings.APP_NAME,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(categories.router)
app.include_router(dashboard.router)
app.include_router(settings_router.router)
app.include_router(snacks.router)
app.include_router(support.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "timezone": app_settings.TIMEZONE,
        "telegram_bot_running": bot_manager.running,
        "telegram_token_configured": bool(app_settings.TELEGRAM_BOT_TOKEN.strip()),
        "scheduler_running": scheduler.running,
    }


static_dir = BASE_DIR / "app" / "static"
static_dir.mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")


@app.get("/")
def redirect_root():
    return RedirectResponse(url="/finance-keuangan-harian")


@app.get("/finance-keuangan-harian")
@app.get("/finance-keuangan-harian/")
def serve_index():
    index_path = static_dir / "index.html"
    return FileResponse(str(index_path))


@app.get("/finance-keuangan-harian/logo.svg")
def serve_logo():
    return FileResponse(str(static_dir / "logo.svg"), media_type="image/svg+xml")
