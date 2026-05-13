from django.db import models
from django.contrib.auth.models import User

class Voter(models.Model):
    """Voter information model"""
    vin = models.CharField(max_length=15, unique=True, primary_key=True)
    full_name = models.CharField(max_length=200)
    state = models.CharField(max_length=100)
    lga = models.CharField(max_length=100)
    ward = models.CharField(max_length=100)
    polling_unit_code = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.full_name} ({self.vin})"
    
    class Meta:
        verbose_name = "Voter"
        verbose_name_plural = "Voters"

class CollectionCenter(models.Model):
    """PVC Collection Center model"""
    center_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    address = models.TextField()
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    operating_hours = models.CharField(max_length=200, default="9am - 4pm, Monday - Friday")
    contact_phone = models.CharField(max_length=15, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Collection Center"
        verbose_name_plural = "Collection Centers"

class PollingUnit(models.Model):
    """Polling Unit model"""
    pu_code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    address = models.TextField()
    latitude = models.DecimalField(max_digits=10, decimal_places=6)
    longitude = models.DecimalField(max_digits=10, decimal_places=6)
    ward = models.CharField(max_length=100)
    lga = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name} ({self.pu_code})"
    
    class Meta:
        verbose_name = "Polling Unit"
        verbose_name_plural = "Polling Units"

class QueueReport(models.Model):
    """Queue status report model"""
    STATUS_CHOICES = [
        ('LOW', 'Low - No wait'),
        ('MODERATE', 'Moderate - 30-60 mins'),
        ('HIGH', 'High - 1-2 hours'),
        ('VERY_HIGH', 'Very High - 2+ hours'),
    ]
    
    report_id = models.CharField(max_length=20, unique=True)
    center = models.ForeignKey(CollectionCenter, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    wait_time_minutes = models.IntegerField()
    reporter_name = models.CharField(max_length=100, blank=True)
    reporter_phone = models.CharField(max_length=15, blank=True)
    comments = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    reported_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"Report {self.report_id} - {self.center.name}"
    
    class Meta:
        verbose_name = "Queue Report"
        verbose_name_plural = "Queue Reports"
        ordering = ['-reported_at']

class VoterAssignment(models.Model):
    """Links voter to collection center and polling unit"""
    voter = models.OneToOneField(Voter, on_delete=models.CASCADE)
    collection_center = models.ForeignKey(CollectionCenter, on_delete=models.CASCADE)
    polling_unit = models.ForeignKey(PollingUnit, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.voter.full_name} - {self.collection_center.name}"
    
    class Meta:
        verbose_name = "Voter Assignment"
        verbose_name_plural = "Voter Assignments"
