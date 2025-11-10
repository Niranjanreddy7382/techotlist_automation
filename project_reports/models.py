from django.db import models
import os
from django.contrib.auth.models import User

# Create your models here.
class Report(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='reports/')
    created_at = models.DateTimeField(auto_now_add=True)
    STATUS_CHOICES = [
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('success', 'Success'),
        ('failed', 'Failed'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='running')

    def __str__(self):
        return self.title
    
    
class Video(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='videos/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class TestResult(models.Model):
    test_name = models.CharField(max_length=255)
    status = models.CharField(max_length=50)  # passed, failed, error
    execution_time = models.FloatField()  # Store execution duration
    error_message = models.TextField(blank=True, null=True)  # Store error details if any
    executed_at = models.DateTimeField(auto_now_add=True)  # Timestamp when test was run

    def __str__(self):
        return f"{self.test_name} - {self.status}"

