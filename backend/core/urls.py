from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from django.urls import path as django_path  # type: ignore[import]
else:
    try:
        # Import for runtime; some editors/linters cannot resolve Django imports.
        # Silence type checkers/linters about unresolved import.
        from django.urls import path as django_path  # type: ignore
    except Exception:
        # Fallback stub for environments where django isn't importable (e.g. linters/editors)
        # This keeps tooling happy; at runtime Django should be available.
        def django_path(route, view, name=None):
            return (route, view, name)

path = django_path

from core import views

app_name = 'core'

urlpatterns = [
    # Basic test endpoint
    path('', views.api_root, name='api-root'),
]