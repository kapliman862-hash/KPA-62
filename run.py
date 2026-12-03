import os
import uvicorn
from app.config import get_settings

if __name__ == "__main__":
    settings = get_settings()
    env_port = os.environ.get("PORT")
    host = "0.0.0.0" if env_port else settings.HOST
    port = int(env_port) if env_port else settings.PORT
    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=False,
        log_level="info",
    )
