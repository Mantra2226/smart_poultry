from django.db import models  # type: ignore
from django.utils import timezone  # type: ignore

from core.models import Flock

class TraceabilityEvent(models.Model):
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE, related_name='traceability_events')
    event_type = models.CharField(max_length=50)  # e.g., 'hatchery_intake', 'harvest', 'delivery'
    description = models.TextField()
    timestamp = models.DateTimeField(default=timezone.now)
    actor = models.CharField(max_length=100, blank=True)  # Person responsible
    metadata = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.flock.batch_id} - {self.event_type}"