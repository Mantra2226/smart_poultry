from django.urls import path, include  # type: ignore

try:
    from django.contrib import admin  # type: ignore
except ImportError:  # Fallback stub for environments where Django isn't available
    class _Site:
        urls = []

    class _Admin:
        site = _Site()

    admin = _Admin()

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
]