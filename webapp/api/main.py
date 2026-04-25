import os
import shutil
from pathlib import Path

import uvicorn

from api.gunicorn_runner import GunicornApplication
from settings import settings



def main() -> None:
    """Entrypoint of the application."""
    if settings.reload:
        uvicorn.run(
            "api.application:get_app",
            workers=settings.workers_count,
            host=settings.host,
            port=settings.port,
            reload=settings.reload,
            log_level=settings.log_level.value.lower(),
            access_log=False,
            factory=True,
        )
    else:
        # We choose gunicorn only if reload
        # option is not used, because reload
        # feature doesn't work with gunicorn workers.
        GunicornApplication(
            "api.application:get_app",
            host=settings.host,
            port=settings.port,
            workers=settings.workers_count,
            factory=True,
            accesslog=None,
            loglevel=settings.log_level.value.lower(),
        ).run()


if __name__ == "__main__":
    main()