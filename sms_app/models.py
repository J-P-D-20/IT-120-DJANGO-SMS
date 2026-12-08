from django.db import models


class SMSLog(models.Model):
    """One row per sending attempt. Used by the Message History page."""

    # "submitted" = the provider accepted our request. It does NOT mean delivered.
    # "failed"    = something went wrong, so the SMS was not submitted.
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
        ordering = ["-created_at"]  # newest first

    def __str__(self):
        return f"{self.recipient} - {self.status}"
