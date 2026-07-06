from django.db import models  # type: ignore
from django.utils import timezone  # type: ignore

class FarmHouse(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200, blank=True)
    capacity = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Flock(models.Model):
    house = models.ForeignKey(FarmHouse, on_delete=models.CASCADE, related_name='flocks')
    batch_id = models.CharField(max_length=50, unique=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    initial_count = models.IntegerField()
    current_count = models.IntegerField()
    breed = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=[
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('harvested', 'Harvested')
    ], default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.batch_id

    class Meta:
        ordering = ['-start_date']