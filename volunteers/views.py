from django.shortcuts import render, redirect
from .forms import VolunteerForm
from .models import Volunteer

def home_view(request):
    """
    Renders the home page.
    """
    return render(request, 'home.html')

def register_view(request):
    """
    Handles the volunteer registration form.
    """
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Redirect to home after successful registration
    else:
        form = VolunteerForm()
    return render(request, 'register.html', {'form': form})

def admin_view(request):
    """
    Renders the admin view with a list of all volunteers.
    Note: In a real application, you would add authentication checks here.
    """
    volunteers = Volunteer.objects.all().order_by('-registration_date')
    return render(request, 'admin.html', {'volunteers': volunteers})
