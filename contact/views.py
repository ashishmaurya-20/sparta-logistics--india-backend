from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import ContactSubmission


def home(request):
    return render(request, 'index.html') 
def contact(request):
    return render(request, 'contact.html') 
def about(request):
    return render(request, 'about.html') 
def services(request):
    return render(request, 'services.html') 
def track(request):
    return render(request, 'track.html') 

def contact_form(request):
    """Handle contact form submission"""
    if request.method == 'POST':
        # Get form data
        first_name = request.POST.get('first_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        city = request.POST.get('city', '').strip()
        inquiry_type = request.POST.get('inquiry_type', 'general')
        message = request.POST.get('message', '').strip()
        
        # Simple validation
        if not email or not city:
            return HttpResponse("Email and City are required fields", status=400)
        
        # Save to database
        contact = ContactSubmission(
            first_name=first_name,
            email=email,
            phone_number=phone_number,
            city=city,
            inquiry_type=inquiry_type,
            message=message
        )
        contact.save()
        
        return HttpResponse("Thank you for your message! We will get back to you soon.")
    
    return HttpResponse("This endpoint only accepts POST requests")
# Create your views here.
