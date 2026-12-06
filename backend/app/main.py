"""FastAPI application entry point."""

from fastapi import FastAPI

from app.core.config import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create the API application, allowing settings to be supplied in tests."""

    resolved_settings = settings or get_settings()
    application = FastAPI(title=resolved_settings.app_name)

    @application.get("/health", tags=["health"])
    def health_check() -> dict[str, str]:
        """Report that the API process is responding."""

        return {"status": "ok"}

    return application


app = create_app()
