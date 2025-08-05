from django import forms
from .models import Internship, Student, Application, Company

class CompanyForm(forms.ModelForm):
    """
    Form for companies to register.
    """
    class Meta:
        model = Company
        fields = ['name', 'website', 'description', 'contact_email']

class InternshipForm(forms.ModelForm):
    """
    Form for companies to create new internship listings.
    """
    class Meta:
        model = Internship
        fields = ['company', 'title', 'description', 'location', 'salary_range']

class ApplicationForm(forms.ModelForm):
    """
    Form for students to apply for an internship.
    """
    class Meta:
        model = Application
        fields = ['student', 'cover_letter']
