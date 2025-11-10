
from django.conf import settings
from django.db import models
from django.utils import timezone
from .choices import InjectionSite


class MedicationDose(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doses')
    taken_at = models.DateTimeField()
    dose = models.CharField(max_length=100)
    injection_site = models.CharField(max_length=20, choices=InjectionSite.choices)
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-taken_at']
        
    def __str__(self):
        return f"{self.user.username} @ {self.taken_at:%Y-%m-%d %H:%M}"


class WellnessLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wellness_logs')
    date = models.DateField()
    symptoms = models.TextField()
    severity = models.PositiveSmallIntegerField(
        default=1,
        choices=[(i, str(i)) for i in range(1, 6)]  # allowed values 1..5, default 1
    )  
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
        
    def __str__(self):
        return f"{self.user.username} {self.date} severity={self.severity}"