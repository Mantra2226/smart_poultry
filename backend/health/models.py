from django.db import models  # type: ignore[reportMissingModuleSource]
from ..core.models import Flock

class MortalityLog(models.Model):
    flock = models.ForeignKey(Flock, on_delete=models.CASCADE, related_name='mortality_logs')
    date = models.DateField()
    count = models.IntegerField()
    cause = models.CharField(max_length=100, choices=[
        ('heat_stress', 'Heat Stress'),
        ('disease', 'Disease'),
        ('poor_feed', 'Poor Feed Quality'),
        ('other', 'Other'),
    ])
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.flock.batch_id} - {self.date} ({self.count})"

    class Meta:
        ordering = ['-date']