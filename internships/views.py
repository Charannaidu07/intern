from django.shortcuts import render, redirect, get_object_or_404
from .forms import InternshipForm, ApplicationForm, CompanyForm
from .models import Internship, Application, Company, Student

def home_view(request):
    """
    Renders the homepage with recent internship listings.
    """
    recent_internships = Internship.objects.filter(is_active=True).order_by('-posted_date')[:5]
    context = {'internships': recent_internships}
    return render(request, 'home.html', context)

def internship_list_view(request):
    """
    Renders a list of all active internships.
    """
    internships = Internship.objects.filter(is_active=True).order_by('-posted_date')
    return render(request, 'internship_list.html', {'internships': internships})

def create_internship_view(request):
    """
    Allows a company to post a new internship.
    Note: In a real app, you'd add user authentication to ensure only companies can do this.
    """
    if request.method == 'POST':
        form = InternshipForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('internship_list')
    else:
        form = InternshipForm()
    return render(request, 'create_internship.html', {'form': form})

def apply_view(request, internship_id):
    """
    Handles the application process for a student.
    Note: A more advanced app would pre-fill student info if logged in.
    """
    internship = get_object_or_404(Internship, pk=internship_id)
    if request.method == 'POST':
        # Assuming student information is submitted along with the cover letter
        # For this example, let's create a new student or get an existing one
        student, created = Student.objects.get_or_create(
            email=request.POST.get('email'),
            defaults={'name': request.POST.get('name')}
        )
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.student = student
            application.internship = internship
            application.save()
            return redirect('internship_list')
    else:
        form = ApplicationForm()
    return render(request, 'apply.html', {'form': form, 'internship': internship})

def application_list_view(request):
    """
    Admin view to see all applications.
    Note: A real app would show applications relevant to the logged-in company.
    """
    applications = Application.objects.all().order_by('-application_date')
    return render(request, 'application_list.html', {'applications': applications})

def company_registration_view(request):
    """
    Handles company registration.
    """
    if request.method == 'POST':
        form = CompanyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Redirect to home after successful registration
    else:
        form = CompanyForm()
    return render(request, 'company_registration.html', {'form': form})

