try:
    from django.apps import AppConfig  # type: ignore
except Exception:  # pragma: no cover - fallback for editors/linters
    # Provide a minimal local fallback to satisfy static analysis in editors
    class AppConfig:  # type: ignore
        pass

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'