from django.db import models


class SMSLog(models.Model):
   
    STATUS_CHOICES = [
        ("submitted", "Submitted"),
        ("failed", "Failed"),
    ]

    recipient = models.CharField(max_length=20)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    error_message = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]  

    def __str__(self):
        return f"{self.recipient} - {self.status}"
