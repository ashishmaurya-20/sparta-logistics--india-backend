
from django.contrib import admin
from .models import ContactSubmission

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'email', 'phone_number', 'city', 'inquiry_type', 'submitted_at')
    list_filter = ('inquiry_type', 'submitted_at', 'city')
    search_fields = ('first_name', 'email', 'phone_number', 'city', 'message')
    readonly_fields = ('submitted_at',)
    list_per_page = 20
# Register your models here.
