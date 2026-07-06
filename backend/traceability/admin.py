from django.contrib import admin  # type: ignore[import]
from .models import TraceabilityEvent

@admin.register(TraceabilityEvent)
class TraceabilityEventAdmin(admin.ModelAdmin):
    list_display = ('flock', 'event_type', 'timestamp', 'actor')
    list_filter = ('event_type',)
    search_fields = ('flock__batch_id', 'description')