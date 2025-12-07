from django.db import models
from django.utils import timezone
class ContactSubmission(models.Model):
    INQUIRY_TYPES = [
        ('general', 'General Inquiry'),
        ('quote', 'Request a Quote'),
        ('tracking', 'Shipment Tracking'),
        ('complaint', 'Complaint'),
        ('partnership', 'Partnership'),
        ('other', 'Other'),
    ]
    
    first_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    city = models.CharField(max_length=100)
    inquiry_type = models.CharField(max_length=20, choices=INQUIRY_TYPES, default='general')
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.first_name} - {self.email} - {self.submitted_at.strftime('%Y-%m-%d %H:%M')}"
    
    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'