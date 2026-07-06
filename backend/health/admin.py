from django.contrib import admin  # type: ignore[import]
from .models import MortalityLog

@admin.register(MortalityLog)
class MortalityLogAdmin(admin.ModelAdmin):
    list_display = ('flock', 'date', 'count', 'cause')
    list_filter = ('cause', 'date')
    search_fields = ('flock__batch_id', 'notes')