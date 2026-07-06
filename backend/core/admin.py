from django.contrib import admin  # type: ignore
from .models import FarmHouse, Flock

@admin.register(FarmHouse)
class FarmHouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'capacity', 'is_active')
    list_filter = ('is_active',)

@admin.register(Flock)
class FlockAdmin(admin.ModelAdmin):
    list_display = ('batch_id', 'house', 'start_date', 'current_count', 'status')
    list_filter = ('status', 'house')
    search_fields = ('batch_id', 'breed')